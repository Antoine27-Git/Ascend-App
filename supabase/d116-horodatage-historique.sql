-- D-116 (P-26) : horodatage par le serveur et historique des versions — à coller tel quel dans Supabase › SQL Editor › Run.
-- Ne supprime rien et ne touche pas aux politiques d'accès existantes. Peut être relancé sans risque.

-- 1. Heure de la modification sur le téléphone (sert à départager deux modifications de la même ligne)
alter table public.trail_items add column if not exists modified_at timestamptz;

-- 2. Heure d'arrivée écrite par le serveur (sert de curseur de lecture : un téléphone dont l'horloge retarde n'est plus ignoré)
--    Format ISO, converti dans le type de la colonne, qu'elle soit en texte ou en date.
create or replace function public.trail_items_horodate() returns trigger language plpgsql as $$
begin
  new := jsonb_populate_record(new, jsonb_build_object('updated_at',
    to_char(clock_timestamp() at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS.US"Z"')));
  return new;
end $$;
drop trigger if exists trail_items_horodate on public.trail_items;
create trigger trail_items_horodate before insert or update on public.trail_items
  for each row execute function public.trail_items_horodate();

-- 3. Historique : la version précédente de chaque ligne est gardée (30 dernières par élément)
create table if not exists public.trail_items_history (
  id bigserial primary key,
  user_id text not null,
  kind text not null,
  key text not null,
  payload jsonb,
  deleted boolean,
  updated_at text,
  modified_at timestamptz,
  archived_at timestamptz not null default now()
);
create index if not exists trail_items_history_cle on public.trail_items_history (user_id, kind, key, id desc);
alter table public.trail_items_history enable row level security;
drop policy if exists "lire son historique" on public.trail_items_history;
create policy "lire son historique" on public.trail_items_history for select using (auth.uid()::text = user_id);

create or replace function public.trail_items_archive() returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into trail_items_history (user_id, kind, key, payload, deleted, updated_at, modified_at)
  values (old.user_id::text, old.kind, old.key, to_jsonb(old.payload), old.deleted, old.updated_at::text, old.modified_at);
  delete from trail_items_history h
   where h.user_id = old.user_id::text and h.kind = old.kind and h.key = old.key
     and h.id < (select min(id) from (select id from trail_items_history
                  where user_id = old.user_id::text and kind = old.kind and key = old.key order by id desc limit 30) t);
  return null;
end $$;
drop trigger if exists trail_items_archive_maj on public.trail_items;
create trigger trail_items_archive_maj after update on public.trail_items
  for each row when (old.payload is distinct from new.payload or old.deleted is distinct from new.deleted)
  execute function public.trail_items_archive();
drop trigger if exists trail_items_archive_suppr on public.trail_items;
create trigger trail_items_archive_suppr after delete on public.trail_items
  for each row execute function public.trail_items_archive();

-- 4. Vérification : doit afficher modified_at, et les trois déclencheurs
select column_name, data_type from information_schema.columns where table_schema = 'public' and table_name = 'trail_items' order by ordinal_position;
select tgname from pg_trigger where tgrelid = 'public.trail_items'::regclass and not tgisinternal;
