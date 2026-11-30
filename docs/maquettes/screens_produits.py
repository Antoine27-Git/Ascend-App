"""Produits nutrition dans le module Nutrition (30/11/2026 soir, v2). python3 render.py screens_produits"""
from screens_saisie3 import *
import screens_bilan2 as B2

B2.X = B2.X + r"""
.scr{background:var(--bg,#f4f6f4);padding:18px 16px}
.mod{background:#fff;border-radius:26px;box-shadow:0 2px 10px rgba(20,40,30,.06);padding:18px 18px 18px;margin-bottom:12px}
.mh{display:flex;align-items:center;gap:14px}.mh .t{flex:1}.mh b{display:block;font-size:19px;font-weight:800}.mh small{color:var(--mut);font-size:14.5px}
.tile{width:52px;height:52px;border-radius:16px;background:#e3f5ea;color:#0b7a4b;display:flex;align-items:center;justify-content:center;flex:none}.tile svg{width:24px;height:24px}
.tog{width:62px;height:36px;border-radius:20px;background:#0b7a4b;position:relative;flex:none}.tog:after{content:'';position:absolute;right:4px;top:4px;width:28px;height:28px;border-radius:50%;background:#fff}
.chv{color:var(--mut);font-size:18px;margin-left:6px}
.sh{color:#0b7a4b;font-weight:800;font-size:13px;letter-spacing:.08em;margin:18px 0 6px}
.mt{font-size:15px;line-height:1.5}
.rg{display:block;text-align:center;padding:14px;border-radius:18px;background:#eef1ee;font-weight:800;font-size:16px;margin-top:14px}
.prl{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:18px;background:#f1faf4;margin-top:4px}
.prl .tile{width:42px;height:42px;border-radius:13px;background:#fff}.prl .t{flex:1}.prl b{display:block;font-size:15.5px}.prl small{color:var(--mut);font-size:13px;font-weight:600}
.am{display:inline-block;background:#fdf0dc;color:#a35a12;border-radius:8px;padding:3px 7px;font-size:11.5px;font-weight:800;margin-left:4px}
.pill{display:inline-block;background:#e3f5ea;color:#0b7a4b;border-radius:9px;padding:4px 9px;font-size:12.5px;font-weight:800;white-space:nowrap}
.prow2{display:flex;align-items:center;gap:12px;padding:12px 0;border-top:1px solid var(--line)}.prow2:first-child{border-top:0}
.prow2 .tile{width:44px;height:44px;border-radius:14px}.prow2 .t{flex:1;min-width:0;text-align:left}.prow2 b{display:block;font-size:15.5px}.prow2 small{color:var(--mut);font-size:13px;font-weight:600}
.prow2 .r{display:flex;flex-direction:column;align-items:flex-end;gap:4px}
.addb{display:flex;align-items:center;justify-content:center;gap:6px;padding:14px;border-radius:18px;background:#0b7a4b;color:#fff;font-weight:800;font-size:15.5px;margin-top:12px}
.fl{font-weight:700;font-size:14px;margin:14px 0 6px;text-align:left}.fl small{color:var(--mut);font-weight:600}
.fi{display:flex;background:#fff;border-radius:14px;box-shadow:inset 0 0 0 1.5px #dfe6e0;padding:12px 14px;font-size:16px;font-weight:700}
.vt{display:grid;grid-template-columns:1fr 1fr 1fr;gap:8px}
.vt div{background:#f1faf4;border-radius:16px;padding:10px 10px 12px;text-align:center}.vt small{display:block;color:#0b7a4b;font-weight:800;font-size:12px;letter-spacing:.03em}
.vt b{display:block;font-size:24px;font-weight:800;margin-top:4px}.vt span{color:var(--mut);font-size:13px;font-weight:700}.vt div.on{box-shadow:inset 0 0 0 2px #0b7a4b;background:#fff}
.ty{display:flex;gap:8px}.ty div{flex:1;display:flex;flex-direction:column;align-items:center;gap:4px;padding:9px 2px;border-radius:14px;background:#fff;box-shadow:inset 0 0 0 1px var(--line);font-size:12px;font-weight:700}
.ty div.on{box-shadow:inset 0 0 0 2px #0b7a4b}.ty .tile{width:34px;height:34px;border-radius:11px}.ty .tile svg{width:18px;height:18px}
.pill.amp{background:#fdf0dc;color:#a35a12}
.del{display:block;text-align:center;color:#c0392b;font-weight:700;font-size:14.5px;margin-top:16px}
"""

PR = [('water_drop', 'Boisson d\'effort', 'flasque · 500 ml', 35, False), ('nutrition', 'Compote', 'gourde de 90 g', 11, True),
      ('nutrition', 'Pâte de fruits', 'pâte de 25 g', 20, True), ('restaurant', 'Barre énergétique', 'barre', 30, True),
      ('bolt', 'Gel', 'gel', 25, True), ('restaurant', 'Purée salée', 'gourde de 90 g · 4 g protéines', 25, True)]


def m1():
    h = ('<div class="scr"><div class="mod"><div class="mh"><span class="tile">' + ic('nutrition') + '</span><div class="t"><b>Nutrition à l\'effort</b><small>Glucides et boisson</small></div><span class="tog"></span><span class="chv">˄</span></div>'
         '<div class="sh">POURQUOI</div><div class="mt">Un intestin qui n\'a jamais reçu de glucides pendant l\'effort tolère mal d\'en recevoir le jour de la course…</div>'
         '<div class="sh">TES RÉGLAGES</div><div class="mt">Presque rien au départ · abondante</div><span class="rg">Régler</span>'
         '<div class="sh">MES PRODUITS</div>'
         '<div class="prl"><span class="tile">' + ic('restaurant') + '</span><div class="t"><b>6 produits</b><small>5 avec des valeurs moyennes <span class="am">≈</span></small></div><span class="chv">›</span></div>'
         '<div class="mini" style="margin-top:8px">Saisis les valeurs nutritionnelles indiquées sur l\'étiquette de tes produits : ta cible progresse d\'après eux.</div>'
         '</div></div>')
    return pg(h, ('1', 'Profil › Tes modules › Nutrition : une section « Mes produits »'), h=860)


def m2():
    rows = ''.join('<div class="prow2"><span class="tile">%s</span><div class="t"><b>%s</b><small>%s</small></div><div class="r"><span class="pill%s">%s%d g</span></div></div>'
                   % (ic(i), n, u, ' amp' if m else '', '≈ ' if m else '', g) for i, n, u, g, m in PR)
    s = (head('Mes produits') + '<div class="mini" style="margin:-4px 4px 10px;text-align:left">Glucides par unité. En orange (≈) : valeur moyenne, à remplacer par les valeurs nutritionnelles indiquées sur l\'étiquette.</div>'
         + card(rows, 'p') + '<div class="addb">+ Ajouter un produit</div>')
    return pg(sheet(s), ('2', 'La liste : icône du type, glucides en pastille (orange si moyenne)'), h=860)


def m3():
    ty = ''.join('<div class="%s"><span class="tile">%s</span>%s</div>' % ('on' if l == 'Fruit' else '', ic(i), l)
                 for i, l in [('water_drop', 'Boisson'), ('nutrition', 'Fruit'), ('restaurant', 'Solide'), ('bolt', 'Gel')])
    s = (head('Compote') + card(
        '<div class="fl" style="margin-top:0">Type</div><div class="ty">' + ty + '</div>'
        '<div class="fl">Nom</div><div class="fi">Compote</div>'
        '<div class="fl">Format <small>· facultatif</small></div><div class="fi">gourde de 90 g</div>'
        '<div class="fl">Valeurs nutritionnelles <small>· pour une unité, indiquées sur l\'étiquette</small></div>'
        '<div class="vt"><div class="on"><small>GLUCIDES</small><b>13</b><span>g</span></div><div><small>PROTÉINES</small><b>—</b><span>g</span></div><div><small>VOLUME</small><b>—</b><span>ml · boisson</span></div></div>', 'p')
         + '<span class="del">Supprimer ce produit</span>')
    return pg(sheet(s, '<div class="foot"><div class="btn pri">Enregistrer</div></div>'), ('3', 'Modifier : type avec icône, valeurs en tuiles'), h=860)


EXPORT = ['m1', 'm2', 'm3']
