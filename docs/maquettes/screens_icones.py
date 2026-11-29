"""Icônes des sports lus sur la montre (29/11/2026). python3 render.py screens_icones"""
from screens_renfo import *
import screens_bilan2 as B2
B2.X = B2.X + ".ics{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.ics div{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:13px;font-weight:700}.ics span{width:46px;height:46px;border-radius:14px;display:flex;align-items:center;justify-content:center}.ics .mi{width:22px;height:22px}"
def t(cls, svg, nom, sous):
    bg = {'ef': '#dcf7e8;color:#0b8f56', 'cf': '#ece7fe;color:#6a4fd0', 'w': '#e6f0fb;color:#2c6fb8', 'a': '#eef1ee;color:#55625c'}[cls]
    return '<div><span style="background:%s">%s</span>%s<small style="font-weight:600;color:var(--mut);text-align:center">%s</small></div>' % (bg, svg, nom, sous)
def i1():
    h = title('1', 'Ce que lit la montre, et dans quelle catégorie ça tombe')
    g = ('<div class="ics">' + t('ef', ic('run'), 'Course à pied', 'course, trail, tapis') + t('w', ic('directions_walk'), 'Marche', 'marche, randonnée') + t('w', ic('directions_bike'), 'Vélo', 'route, VTT, home-trainer')
         + t('w', ic('pool'), 'Natation', 'piscine, eau libre') + t('cf', ic('fitness'), 'Renforcement', 'muscu, CrossFit') + t('a', ic('exercise'), 'Autre', 'tout le reste') + '</div>')
    h += '<div class="fr" style="margin-bottom:4px">' + card(g, 'p') + '</div>'
    h += '<div class="mini" style="margin:0 4px">Seule la course à pied compte dans ta course (plan, règle des 30 jours). Les autres sont enregistrées avec leur durée et ton effort, sans toucher au plan.</div>'
    h += title('2', 'Logo « Autre » : 3 choix')
    g = '<div class="ics">' + t('a', ic('exercise'), 'A', 'haltère') + t('a', ic('ecg_heart'), 'B', 'cœur') + t('a', ic('sports_gymnastics'), 'C', 'silhouette') + '</div>'
    h += '<div class="fr">' + card(g, 'p') + '</div>'
    h += title('3', 'Vélo : 2 choix')
    g = '<div class="ics">' + t('w', ic('directions_bike'), 'A', 'cycliste') + t('w', ic('pedal_bike'), 'B', 'vélo seul') + '</div>'
    h += '<div class="fr">' + card(g, 'p') + '</div>'
    return B2.doc(h)
EXPORT = ['i1']
