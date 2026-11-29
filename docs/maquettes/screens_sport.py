"""Sport de la sortie : auto (type Garmin) ou à la main (29/11/2026). python3 render.py screens_sport"""
from screens_saisie3 import *
import screens_saisie3 as S3
import screens_bilan2 as B2

B2.X = B2.X + r"""
.spg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px}
.spg div{display:flex;flex-direction:column;align-items:center;gap:5px;padding:10px 4px;border-radius:14px;background:#fff;box-shadow:0 0 0 1px var(--line) inset;font-size:13px;font-weight:700;text-align:center;white-space:nowrap}
.spg div span{width:36px;height:36px;border-radius:11px;display:flex;align-items:center;justify-content:center}
.spg div .mi{width:20px;height:20px}
.spg div.on{box-shadow:0 0 0 2px var(--ink) inset}
.sopt{display:flex;align-items:center;gap:12px;padding:11px 4px;border-top:1px solid var(--line)}
.sopt:first-of-type{border-top:0}
.sopt span.i{width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;flex:none}
.sopt span.i .mi{width:20px;height:20px}
.sopt b{font-size:15.5px}.sopt small{display:block;color:var(--mut);font-size:13px;font-weight:600}
.sopt .ck{margin-left:auto;font-weight:800;color:var(--mintT);font-size:18px}
.tch{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}.tch div{padding:8px 12px;border-radius:12px;background:var(--chip);font-weight:700;font-size:14px}
.tch div.on{background:var(--ink);color:#fff}
"""

COUL = {'run': '#dcf7e8;color:#0b8f56', 'w': '#e6f0fb;color:#2c6fb8', 'cf': '#ece7fe;color:#6a4fd0', 'a': '#eef1ee;color:#55625c'}
SPORTS = [('run', 'run', 'Course à pied', 'course, trail, tapis'), ('directions_walk', 'w', 'Marche', 'marche, randonnée'),
          ('directions_bike', 'w', 'Vélo', 'route, VTT, home-trainer'), ('pool', 'w', 'Natation', 'piscine, eau libre'),
          ('fitness', 'cf', 'Renforcement', 'muscu, CrossFit'), ('ecg_heart', 'a', 'Autre', 'tout le reste')]


def logo(k, c, size=''):
    return '<span class="i" style="background:%s">%s</span>' % (COUL[c], ic(k))


def entete(sport, ico, c, quand):
    return ('<div class="sec">Lu sur ta montre</div>'
            '<div class="okh" style="padding:0 4px;align-items:center"><span style="width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;background:%s">%s</span>'
            '<div><div style="font-weight:800;font-size:16px">%s · %s</div><div class="mini">Lozanne Marche</div></div></div>' % (COUL[c], ic(ico), sport, quand))


def sp1():
    s = (head('Valider ma séance') + '<div style="padding:0 4px">' + steps(2) + '</div>' + entete('Marche', 'directions_walk', 'w', 'sam. 28 nov.')
         + '<div class="tl4"><div class="tc"><small>Durée</small><b>50 min</b></div><div class="tc"><small>Distance</small><b>3,5</b><small>km</small></div>'
         '<div class="tc"><small>D+</small><b>40</b><small>m</small></div><div class="tc"><small>FC moy.</small><b>98</b><small>bpm</small></div></div>'
         '<div class="cd" style="margin-top:8px"><div class="kv"><span>Sport</span><b>Marche<br><small>lu sur ta montre · <span class="lk">Changer</span></small></b></div>'
         '<div class="kv"><span>Compte pour</span><b>Hors plan<br><small>ne compte pas dans ta course</small></b></div></div>'
         '<div class="mini" style="margin:8px 4px 0">Une donnée est fausse ? <span class="lk">Corriger</span></div>' + S3.perception())
    return pg(sheet(s, '<div class="foot"><div class="btn pri">Valider</div></div>'), ('1', 'Sortie de la montre : le sport est lu, tu peux le changer'), h=1000)


def sp2():
    rows = ''.join('<div class="sopt">%s<div><b>%s</b><small>%s</small></div>%s</div>' % (logo(k, c), n, sub, '<span class="ck">✓</span>' if n == 'Marche' else '')
                   for k, c, n, sub in SPORTS)
    s = (head('Quel sport ?') + '<div class="mini" style="margin:-4px 4px 12px">sam. 28 nov. · 50 min · ta montre a lu « Marche »</div>'
         + card(rows, 'p')
         + '<div class="mini" style="margin:10px 4px 0">Seule la course à pied compte dans ton plan et la règle des 30 jours. Ton choix est gardé : la montre ne l\'écrase plus.</div>')
    return pg(sheet(s), ('2', 'Changer : la liste des 6 sports'), h=760)


def sp3():
    grid = '<div class="spg">' + ''.join('<div class="%s"><span style="background:%s">%s</span>%s</div>' % ('on' if n == 'Course à pied' else '', COUL[c], ic(k), n)
                                         for k, c, n, sub in SPORTS) + '</div>'
    types = '<div class="tch"><div class="on">Endurance</div><div>Sortie longue</div><div>Qualité</div><div>Descentes</div><div>Course</div></div>'
    s = (head('Nouvelle séance') + '<div style="padding:0 4px">' + steps(2) + '</div>'
         + '<div class="sec">Sport</div>' + card(grid, 'p')
         + '<div class="sec">Type de course</div>' + card(types + '<div class="mini" style="margin-top:8px">N\'apparaît que pour la course à pied.</div>', 'p')
         + '<div class="sec">Ta sortie</div>' + card('<div class="kv" style="padding-top:0"><span>Date</span><b>dim. 29 nov.</b></div><div class="kv"><span>Durée</span><b>45 min</b></div><div class="kv"><span>Distance · D+</span><b>7,2 km · 90 m</b></div>', 'p'))
    return pg(sheet(s, '<div class="foot"><div class="btn pri">Suivant</div></div>'), ('3', 'Saisie à la main : le sport d\'abord, mêmes logos'), h=920)


EXPORT = ['sp1', 'sp2', 'sp3']
