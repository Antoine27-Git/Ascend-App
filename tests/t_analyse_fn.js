/* D-124 : fonction Supabase analyze-session, exécutée ici avec un faux service (aucun appel réel). Lance : node t_analyse_fn.js (Node 22.18 ou plus) */
const fs=require('fs'),path=require('path'),{stripTypeScriptTypes}=require('module');
const src=fs.readFileSync(path.join(__dirname,'../supabase/functions/analyze-session/index.ts'),'utf8');
let ok=true;const t=(n,c,d)=>{console.log((c?'✓ ':'✗ ')+n+(d?' ('+d+')':''));if(!c)ok=false;};
let h,env={ANTHROPIC_API_KEY:'x'},vu,rep;
const Deno={serve:f=>h=f,env:{get:k=>env[k]}},faux=async(u,o)=>{vu=JSON.parse(o.body);return new Response(JSON.stringify({content:[{type:'text',text:rep}],stop_reason:'end_turn'}),{status:200});};
new Function('Deno','fetch',stripTypeScriptTypes(src))(Deno,faux);
const go=async(b,r)=>{rep=typeof r==='string'?r:JSON.stringify(r);const x=await h(new Request('http://x',{method:'POST',body:JSON.stringify(b)}));return x.json();};
(async()=>{
  const B={bilan:{type:'long',dessusBase:49,hautBase:155,nutrition:{reel_gh:20,cible_gh:40}},model:'claude-sonnet-5-6'};
  let o=await go(B,{ecart:{toi:'Facile',donnees:'49 %'},interpretation:'I',conseil:'C',avis:'maintenu'});
  t('première analyse : v 2, écart lu, pas d\'avis',o.v===2&&o.ecart.toi==='Facile'&&o.ecart.donnees==='49 %'&&o.avis===null&&o.interpretation==='I');
  t('première analyse : pas de consigne de révision, Sonnet 5.6, nutrition transmise',!/RÉVISION/.test(vu.system)&&vu.model==='claude-sonnet-5-6'&&/reel_gh/.test(vu.messages[0].content));
  o=await go(B,{ecart:{toi:'Facile',donnees:''},interpretation:'I',conseil:'C'});t('écart incomplet : ignoré',o.ecart===null);
  o=await go(Object.assign({precedente:{interpretation:'AVANT'},remarque:'pas d\'accord'},B),{avis:'maintenu',pourquoi:'P',interpretation:'I',conseil:'C',ecart:null});
  t('révision : avis et raison lus',o.avis==='maintenu'&&o.pourquoi==='P');
  t('révision : première analyse et remarque transmises, consigne ajoutée',/AVANT/.test(vu.messages[0].content)&&/pas d'accord/.test(vu.messages[0].content)&&/RÉVISION/.test(vu.system));
  o=await go(Object.assign({precedente:{}},B),{avis:'autre',interpretation:'I',conseil:'C'});t('avis inconnu : null',o.avis===null);
  o=await go(B,'texte libre');t('réponse hors format : texte brut',o.texte==='texte libre'&&o.v===2);
  o=await go({bilan:{},model:'inconnu'},{interpretation:'I',conseil:'C'});t('modèle inconnu : Sonnet 5.6',vu.model==='claude-sonnet-5-6');
  if(!ok)process.exitCode=1;})();
