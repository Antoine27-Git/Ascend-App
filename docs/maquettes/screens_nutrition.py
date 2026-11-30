"""Lot nutrition (30/11/2026) : produits comptés, conseils vulgarisés, entraînement du ventre (D-104).
python3 render.py screens_nutrition
"""
from screens_saisie3 import *
import screens_bilan2 as B2

B2.X = B2.X + r"""
.prow{display:flex;align-items:center;gap:10px;padding:11px 0;border-top:1px solid var(--line)}
.prow:first-child{border-top:0}
.prow .tx{flex:1;min-width:0}.prow .tx b{display:block;font-size:15px}.prow .tx small{color:var(--mut);font-size:12.5px;font-weight:600}
.prow .g{font-weight:800;font-size:15px;white-space:nowrap}.prow .g span{color:var(--mut);font-weight:600;font-size:12.5px}
.prow .ed{color:var(--mintT);font-weight:700;font-size:13.5px}
.ctr{display:flex;align-items:center;gap:8px}
.ctr i{width:34px;height:34px;border-radius:11px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:800;font-size:19px;background:#fff;box-shadow:inset 0 0 0 1.5px #dfe6e0;color:var(--ink)}
.ctr i.p{background:var(--mintT);color:#fff;box-shadow:none}
.ctr b{min-width:16px;text-align:center;font-size:17px}
.tot{display:flex;align-items:baseline;justify-content:space-between;margin-top:10px;padding:12px 14px;border-radius:16px;background:#eefaf3}
.tot b{font-size:22px;font-weight:800}.tot small{color:var(--mut);font-weight:600;font-size:12.5px}
.bar{height:8px;border-radius:5px;background:#e3ebe5;margin-top:8px;overflow:hidden}.bar i{display:block;height:100%;background:var(--mintT);border-radius:5px}
.cs{display:flex;gap:11px;padding:11px 0;border-top:1px solid var(--line)}.cs:first-child{border-top:0}
.cs .e{flex:none;width:30px;height:30px;border-radius:10px;background:#eefaf3;display:flex;align-items:center;justify-content:center;font-size:16px}
.cs b{display:block;font-size:15px;margin-bottom:2px}.cs div{font-size:14px;line-height:1.45}.cs .m{color:var(--mut)}
.vtr{display:inline-block;font:700 12px/1 Inter,sans-serif;color:#6a4fd0;background:#ece7fe;border-radius:7px;padding:5px 8px;margin:2px 0 6px}
"""

PROD = [('Compote', 'gourde de 90 g', 13, 0, 0), ('Pâte de fruits', 'à l\'unité', 10, 0, 0), ('Barre', 'barre de 40 g', 28, 6, 0),
        ('Purée de patate douce', 'gourde de 100 g', 18, 2, 0), ('Boisson d\'effort', 'flasque', 35, 0, 500)]


def compo(g, p, ml):
    t = ['%d g glucides' % g]
    if p: t.append('%d g protéines' % p)
    if ml: t.append('%d ml' % ml)
    return ' · '.join(t)


def tiles(a, b, c):
    return '<div class="tl" style="grid-template-columns:repeat(3,1fr)">' + ''.join('<div class="tc"><small>%s</small><b>%s</b><small>%s</small></div>' % x for x in (a, b, c)) + '</div>'


def n1():
    rows = ''.join('<div class="prow"><div class="tx"><b>%s</b><small>%s</small><small style="display:block;color:var(--ink)">%s</small></div><span class="ed">Modifier</span></div>' % (n, u, compo(g, p, ml)) for n, u, g, p, ml in PROD)
    s = (head('Mes produits') + '<div class="mini" style="margin:-4px 4px 12px">Ce que tu emportes d\'habitude. Recopie l\'étiquette une seule fois ; après la sortie, tu n\'auras plus qu\'à compter.</div>'
         + card(rows, 'p') + '<div class="btn sec" style="margin-top:12px">+ Ajouter un produit</div>')
    return pg(sheet(s), ('1', 'Profil › Nutrition : tes produits, saisis une fois'), h=820)


def champ(l, v, u, sub=''):
    return '<div style="margin-top:12px"><div class="f" style="font-weight:700;font-size:14px;margin-bottom:6px">%s %s</div><div class="field" style="display:flex;background:#fff;border-radius:13px;box-shadow:inset 0 0 0 1.5px #dfe6e0;padding:12px 14px;font-size:16px;font-weight:700">%s<span class="mut" style="margin-left:auto;font-size:14px;color:var(--mut)">%s</span></div></div>' % (l, '<small style="color:var(--mut);font-weight:600">' + sub + '</small>' if sub else '', v, u)


def n1b():
    s = (head('Nouveau produit') + card(champ('Nom', 'Barre', '') + champ('Glucides', '28', 'g', '· ligne « glucides » de l\'étiquette')
                                       + champ('Protéines', '6', 'g', '· facultatif') + champ('Volume', '', 'ml', '· seulement pour une boisson') + '<div style="height:12px"></div>', 'p')
         + '<div class="mini" style="margin:10px 4px 0">Les glucides, ce sont les sucres et les féculents : c\'est le carburant de tes muscles quand tu cours longtemps.</div>')
    return pg(sheet(s, '<div class="foot"><div class="btn pri">Enregistrer</div></div>'), ('1b', 'Ajouter un produit : 3 chiffres de l\'étiquette'), h=820)


def n2():
    nb = {'Compote': 2, 'Pâte de fruits': 1, 'Barre': 1, 'Purée de patate douce': 0, 'Boisson d\'effort': 2}
    rows = ''.join('<div class="prow"><div class="tx"><b>%s</b><small>%s</small></div><div class="ctr"><i>−</i><b>%d</b><i class="p">+</i></div></div>' % (n, u, nb[n]) for n, u, g, p, ml in PROD)
    s = (head('Valider ma séance') + '<div style="padding:0 4px">' + steps(2) + '</div>'
         + '<div class="sec">Ce que tu as pris · 2 h 40</div>' + card(rows, 'p')
         + tiles(('Glucides', '50 g/h', 'cible 41 g/h ✓'), ('Boisson', '1 L', '375 ml/h'), ('Protéines', '8 g', 'en tout'))
         + '<div class="mini" style="margin:8px 4px 0">Cible atteinte : elle montera de 6 g/h la semaine prochaine si ton ventre a suivi.</div>'
         + '<div class="lbl"><span>Ton ventre pendant la sortie</span></div><div class="chips"><span style="background:var(--mintT);color:#fff">Aucune gêne</span><span>Léger</span><span>Gênant</span><span>Arrêt</span></div>')
    return pg(sheet(s, '<div class="foot"><div class="btn pri">Valider</div></div>'), ('2', 'Après la sortie : tu comptes, l\'appli calcule les 3'), h=1000)


def conseil(e, t, txt):
    return '<div class="cs"><span class="e">%s</span><div><b>%s</b>%s</div></div>' % (e, t, txt)


def emporte(items, dur, calc):
    li = ''.join('<div class="prow"><div class="tx"><b>%s</b></div><div class="g">%s</div></div>' % (n, q) for n, q in items)
    return ('<div class="sec">À emporter · %s</div>' % dur + card(li, 'p') + calc)


def n3():
    calc = tiles(('Glucides', '45 g/h', 'cible 41 g/h'), ('Boisson', '500 ml/h', 'selon ta soif'), ('Protéines', '—', 'pas utile < 4 h'))
    c = (conseil('⏱', 'Commence tôt, un peu à la fois', 'Dès la première demi-heure, toutes les 20 minutes, sans attendre d\'avoir faim.')
         + conseil('💧', 'Bois quand tu as soif', 'Environ une flasque par heure, plus s\'il fait chaud. <span class="m">Pas besoin de pastilles de sel.</span>'))
    s = (head('Sortie longue · dim. 6 déc.', '2 h 40 · 450 m D+')
         + emporte([('Boisson d\'effort', '3 flasques'), ('Pâte de fruits', '3')], '2 h 40', calc)
         + '<div class="sec">Comment</div>' + card(c, 'p'))
    return pg(sheet(s), ('3', 'Fiche de séance : ce que tu emportes, le calcul en dessous'), h=900)


def n3b():
    calc = tiles(('Glucides', '65 g/h', 'cible 65 g/h'), ('Boisson', '500 ml/h', 'selon ta soif'), ('Protéines', '13 g', 'toutes les 2 h'))
    c = (conseil('🍬', 'Mélange les sucres', 'Au-delà de 60 g de glucides par heure, ton ventre ne fait plus passer un seul type de sucre. Ta boisson d\'effort en mélange deux : garde-la.')
         + conseil('🧀', 'Ajoute du salé', 'Toutes les 2 heures, quelque chose de salé avec un peu de protéines. <span class="m">Le sucré finit par écœurer.</span>'))
    s = (head('Sortie longue · dim. 4 avril', '4 h 30 · 1400 m D+')
         + emporte([('Boisson d\'effort', '5 flasques'), ('Barre', '3'), ('Purée de patate douce', '2')], '4 h 30', calc)
         + '<div class="sec">Comment</div>' + card(c, 'p'))
    return pg(sheet(s), ('3b', 'Plus tard : au-delà de 60 g/h et de 4 h'), h=900)


def n4():
    calc = tiles(('Glucides', '45 g/h', 'cible 47 g/h'), ('Boisson', '500 ml', 'selon ta soif'), ('Protéines', '—', ''))
    s = (head('Endurance · mer. 3 mars', '1 h 05') + '<span class="vtr">Entraînement du ventre</span>'
         + emporte([('Boisson d\'effort', '1 flasque'), ('Pâte de fruits', '1')], '1 h 05', calc)
         + '<div class="sec">Pourquoi manger sur 1 h ?</div>'
         + card(conseil('🎯', 'Pour habituer ton ventre', 'Pas pour l\'énergie : 1 h, tu tiendrais sans. Ton ventre apprend à digérer en courant, comme tes jambes, en répétant. Objectif : 60 g/h le 8 mai.'), 'p'))
    return pg(sheet(s), ('4', '10 semaines avant le 50 km : « Entraînement du ventre »'), h=900)


EXPORT = ['n1', 'n1b', 'n2', 'n3', 'n3b', 'n4']


# --- 30/11 après-midi : réel contre cible, totaux discrets, produits ajoutés depuis une liste ---
B2.X = B2.X + r"""
.rvc{padding:4px 0}.rvc .l{display:flex;align-items:baseline;gap:8px;padding:10px 0 4px}.rvc .l b{font-size:14.5px;min-width:84px}
.rvc .l span{margin-left:auto;font-size:14px;font-weight:700}.rvc .l span small{color:var(--mut);font-weight:600}
.rvc .bar{margin:0 0 6px}.rvc .ok{color:var(--mintT)}.rvc .ko{color:#c2410c}
.sel{display:flex;align-items:center;justify-content:space-between;padding:12px 14px;border-radius:13px;background:#fff;box-shadow:inset 0 0 0 1.5px #dfe6e0;font-weight:700;font-size:15px;margin-top:10px}
.sel span{color:var(--mut)}
.dd{margin-top:6px;border-radius:14px;background:#fff;box-shadow:0 8px 24px rgba(0,0,0,.12);overflow:hidden}
.dd div{padding:12px 14px;border-top:1px solid var(--line);font-size:15px;font-weight:600}.dd div:first-child{border-top:0}.dd small{display:block;color:var(--mut);font-size:12.5px}
.calc{border-top:1px solid var(--line);margin-top:6px;padding-top:6px}
.calc div{display:flex;justify-content:space-between;font-size:13.5px;padding:3px 0;color:var(--mut);font-weight:600}.calc div b{color:var(--ink);font-weight:700}
"""


def ligne_rvc(n, reel, cible, pct, cls, note=''):
    return ('<div class="l"><b>%s</b><span class="%s">%s</span><span style="margin-left:0"><small>&nbsp;/ %s</small></span></div>' % (n, cls, reel, cible)
            + '<div class="bar"><i style="width:%d%%;%s"></i></div>' % (min(pct, 100), '' if cls == 'ok' else 'background:#f59e0b') + ('<div class="mini" style="margin:-2px 0 4px">%s</div>' % note if note else ''))


def n2c():
    rows = ''.join('<div class="prow"><div class="tx"><b>%s</b><small>%s</small></div><div class="ctr"><i>−</i><b>%d</b><i class="p">+</i></div></div>' % (n, d, k)
                   for n, d, k in [('Boisson d\'effort', 'flasque · 35 g', 3), ('Pâte de fruits', '10 g', 1), ('Barre Clif', '45 g · 9 g protéines', 1)])
    rvc = ('<div class="rvc">' + ligne_rvc('Glucides', '49 g/h', '47 cible', 100, 'ok') + ligne_rvc('Boisson', '560 ml/h', '800 cible', 70, 'ko', 'Repère seulement : bois selon ta soif.')
           + '<div class="l"><b>Protéines</b><span>9 g</span><span style="margin-left:0"><small>&nbsp;· utile au-delà de 4 h</small></span></div>' + '</div>')
    s = (head('Valider ma séance') + '<div style="padding:0 4px">' + steps(2) + '</div>'
         + '<div class="sec">Ce que tu as pris · 2 h 40</div>'
         + card('<div class="mini" style="margin-bottom:4px">Prérempli avec ce qui était prévu : corrige ce qui a changé.</div>' + rows
                + '<div class="sel">+ Ajouter un produit<span>▾</span></div>', 'p')
         + '<div class="sec">Réel / cible de la séance</div>' + card(rvc, 'p'))
    return pg(sheet(s, '<div class="foot"><div class="btn pri">Valider</div></div>'), ('2c', 'Saisie : prérempli avec le prévu, réel contre cible'), h=1000)


def n2d():
    dd = ('<div class="dd"><div>Compote<small>13 g</small></div><div>Barre Clif<small>45 g · 9 g protéines</small></div><div>Barre Overstim<small>25 g · 3 g protéines</small></div>'
          '<div>Purée de patate douce<small>18 g · 2 g protéines</small></div><div style="color:var(--mintT)">+ Nouveau produit…</div></div>')
    s = (head('Valider ma séance') + '<div class="sec">Ce que tu as pris · 2 h 40</div>'
         + card('<div class="prow"><div class="tx"><b>Boisson d\'effort</b><small>flasque · 35 g</small></div><div class="ctr"><i>−</i><b>3</b><i class="p">+</i></div></div>'
                + '<div class="sel" style="box-shadow:inset 0 0 0 2px var(--mintT)">+ Ajouter un produit<span>▴</span></div>' + dd, 'p'))
    return pg(sheet(s), ('2d', '« Ajouter un produit » : la liste de tes produits'), h=760)


def n3c():
    items = ''.join('<div class="prow"><div class="tx"><b>%s</b><small>%s</small></div><div class="g">%s</div></div>' % x
                    for x in [('Boisson d\'effort', 'flasque de 500 ml · 35 g', '3 flasques'), ('Pâte de fruits', '10 g', '2'), ('Eau', 'en plus des flasques', '≈ 0,6 L')])
    calc = ('<div class="calc"><div><span>Glucides</span><b>125 g, soit 47 g/h (ta cible)</b></div>'
            '<div><span>À boire</span><b>1,5 L + 0,6 L = 2,1 L</b></div><div><span></span><b style="font-weight:600;color:var(--mut)">soit 800 ml/h, à ajuster selon ta soif</b></div></div>')
    c = (conseil('⏱', 'Commence tôt, un peu à la fois', 'Dès la première demi-heure, toutes les 20 minutes, sans attendre d\'avoir faim.')
         + conseil('💧', 'Bois quand tu as soif', 'Pas besoin de pastilles de sel.'))
    s = (head('Sortie longue · dim. 6 déc.', '2 h 40 · 450 m D+') + '<div class="sec">À emporter</div>' + card(items + calc, 'p')
         + '<div class="sec">Comment</div>' + card(c, 'p'))
    return pg(sheet(s), ('3c', 'Fiche : le calcul en petit, dans la même case'), h=820)


EXPORT = ['n2c', 'n2d', 'n3c']
