"""Lot régularité (29/11/2026) : semaine chargée (P-02), question de la sortie longue (P-31), alerte de fenêtre (P-05).
python3 render.py screens_regularite"""
from screens_renfo import *
from screens_montre import ligne
import screens_bilan2 as B2
B2.X = B2.X + r"""
.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}.chips span{border-radius:999px;padding:8px 12px;font-weight:700;font-size:14px;background:#eef1ee}
.chips span.on{background:var(--deep);color:#fff}
.q{font-size:13px;font-weight:800;letter-spacing:.04em;text-transform:uppercase;color:var(--mut);margin-top:14px}
.bt2{display:flex;gap:8px;margin-top:14px}.bt2 div{flex:1;text-align:center;border-radius:14px;padding:11px 4px;font-weight:800;font-size:14.5px;white-space:nowrap}
.dl2 .r{display:flex;align-items:center;gap:12px;padding:10px 0;border-top:1px solid var(--line)}.dl2 .r:first-child{border-top:0}
.dl2 .dj{width:34px;line-height:1.05}.dl2 .dj small{display:block;font-size:12px;font-weight:700;color:var(--mut)}.dl2 .dj b{font-size:17px;font-weight:800}
.dl2 .ic{width:38px;height:38px;border-radius:12px;display:flex;align-items:center;justify-content:center}.dl2 .ic .mi{width:19px;height:19px}
.dl2 .ef{background:#dcf7e8;color:#0b8f56}.dl2 .cf{background:#ece7fe;color:#6a4fd0}.dl2 .sl{background:#ffeedd;color:#d1601a}
.dl2 .tx{flex:1}.dl2 .tx b{display:block;font-size:15.5px;font-weight:800}.dl2 .tx span{font-size:13px;color:var(--mut)}
.dl2 .gris{opacity:.42}.dl2 .gris b{text-decoration:line-through}
.tag{font:700 12px/1 Inter,sans-serif;border-radius:999px;padding:6px 9px;background:#f1eee6;color:#7a6d52;white-space:nowrap}
.ban{background:#fff6e6;border-radius:16px;padding:12px 14px;font-size:14.5px;line-height:1.45}
"""
def jr(j, n, cls, ico, t, sub, tag='', gris=False):
    return '<div class="r%s"><div class="dj"><small>%s</small><b>%s</b></div><span class="ic %s">%s</span><div class="tx"><b>%s</b><span>%s</span></div>%s</div>' % (
        ' gris' if gris else '', j, n, cls, ic(ico), t, sub, tag)
def r1():
    h = title('1', 'Semaine chargée : un bouton dans l\'onglet Semaine')
    s = (head('Semaine chargée ?') + '<div style="font-size:15px;line-height:1.5;margin:-4px 2px 4px">Boulot, déplacement, enfants : quand la semaine déborde, garde l\'essentiel.</div>'
         + '<div class="q">Quelle semaine ?</div><div class="chips"><span class="on">Cette semaine</span><span>La semaine prochaine</span></div>'
         + '<div class="res" style="margin-top:14px"><b>Ta sortie longue reste</b> (tu peux la déplacer dans la semaine). Les autres courses sont retirées : elles ne comptent <b>ni comme manquées, ni comme fatigue</b>. Le renforcement devient facultatif.</div>'
         + '<div class="mini" style="margin-top:8px">Pourquoi : la sortie longue est la seule séance qui progresse. La garder protège ta progression ; perdre une endurance ne coûte presque rien.</div>'
         + '<div class="btn pri" style="margin-top:14px">Activer pour cette semaine</div><div class="lnk2" style="text-align:center;margin-top:10px;color:var(--mut);font-weight:700">Annuler</div>')
    return pg(sheet(s), ('1', 'Semaine chargée : on garde la sortie longue, le reste ne compte pas'), h=700)
def r2():
    h = title('2', 'Semaine chargée activée : ce que montre l\'onglet Semaine')
    lst = ('<div class="dl2">' + jr('Mar', 1, 'ef', 'run', 'Endurance', '47 min', '<span class="tag">Retirée</span>', True)
           + jr('Jeu', 3, 'cf', 'fitness', 'Renforcement', 'facultatif', '<span class="tag" style="background:#eef1ee;color:var(--mut)">Facultatif</span>')
           + jr('Dim', 6, 'sl', 'terrain', 'Sortie longue', '1 h 15 · 100 à 200 m de D+') + '</div>')
    h += '<div class="fr">' + card('<div class="ban"><b>Semaine chargée</b> · seule ta sortie longue compte. <b style="color:var(--mintT)">Annuler</b></div><div style="height:10px"></div>' + lst, 'p') + '</div>'
    h += '<div class="mini" style="margin:0 4px 4px">Pas de « Séance non saisie » pour une séance retirée. L\'appli ne l\'active jamais seule : elle le propose quand deux courses de la semaine sont déjà manquées.</div>'
    return B2.doc(h)
def r3():
    h = title('3', 'Le lundi, sur l\'accueil : quand fais-tu ta sortie longue ?')
    c = ('<div class="h2">Ta sortie longue cette semaine</div><div class="mini">1 h 15 · prévue dimanche</div>'
         '<div class="q">Quel jour ?</div><div class="chips"><span class="on">Sam.</span><span>Dim.</span></div>'
         '<div class="q">Quand ?</div><div class="chips"><span class="on">Matin</span><span>Midi</span><span>Après-midi</span><span>Soir</span></div>'
         '<div class="q">Et si ça tombe à l\'eau ?</div><div class="chips"><span class="on">Dim.</span><span>Pas de secours</span></div>'
         '<div class="bt2"><div style="background:#ecd08f;color:#4a3608">C\'est noté</div><div style="background:#eef1ee">Pas cette semaine</div></div>')
    h += '<div class="fr">' + card(c, 'p') + '</div>'
    h += cas('A', 'Une fois répondu : une ligne, sur la carte du jour concerné')
    h += '<div class="fr" style="margin-bottom:4px">' + card('<div class="mini" style="margin:0"><b style="color:var(--ink)">Samedi matin</b> · secours : dimanche · <b style="color:var(--mintT)">Changer</b></div>', 'p') + '</div>'
    h += '<div class="mini" style="margin:0 4px 4px">Choisir un autre jour déplace la sortie longue (même règle que « Déplacer »). Le secours est un jour plus tard dans la même semaine : si samedi passe sans sortie, dimanche matin l\'accueil propose « La faire aujourd\'hui ». Pas de compteur de séries, pas de rouge si elle saute : la question revient lundi prochain.</div>'
    return B2.doc(h)
def r4():
    h = title('4', 'Une semaine avant : ta plus longue sortie va sortir de la fenêtre de 30 jours')
    c = ('<div class="h2"><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#f5a623;margin-right:8px"></span>Ta référence expire bientôt</div>'
         '<div style="font-size:14.5px;line-height:1.5;margin-top:6px;color:var(--mut)">Ta plus longue sortie (<b style="color:var(--ink)">4 h 35</b>, le 20 juin) sortira de ta fenêtre de 30 jours le 20 juillet. '
         'Sans sortie longue d\'ici là, ta prochaine sortie longue repartira de <b style="color:var(--ink)">3 h 20</b>.</div>'
         '<div class="bt2"><div style="background:#ecd08f;color:#4a3608">J\'ai compris</div></div>')
    h += '<div class="fr" style="margin-bottom:4px">' + card(c, 'p') + '</div>'
    h += '<div class="mini" style="margin:0 4px 4px">Information seule, sous la semaine. N\'apparaît que pour une sortie de plus d\'1 h (en dessous, l\'appli garde déjà la mémoire de tes sorties).</div>'
    return B2.doc(h)

def al(titre, txt):
    return ('<div class="h2"><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#f5a623;margin-right:8px"></span>' + titre + '</div>'
            '<div style="font-size:14.5px;line-height:1.45;margin-top:6px;color:var(--mut)">' + txt + '</div>'
            '<div class="bt2" style="margin-top:12px"><div style="background:#ecd08f;color:#4a3608">J\'ai compris</div></div>')
def r1b():
    s = (head('Semaine chargée ?') + '<div class="chips" style="margin-top:0"><span class="on">Cette semaine</span><span>La semaine prochaine</span></div>'
         + '<div style="font-size:15px;line-height:1.5;margin-top:14px">Ta <b>sortie longue reste</b>. Le reste devient <b>facultatif</b> : fait, il compte ; pas fait, il ne compte ni comme manqué, ni comme fatigue.</div>'
         + '<div class="btn pri" style="margin-top:16px">Activer</div>')
    return pg(sheet(s), ('1', 'Semaine chargée, version allégée : tout devient facultatif sauf la sortie longue'), h=470)
def r2b():
    h = title('2', 'Dans l\'onglet Semaine')
    lst = ('<div class="dl2">' + jr('Mar', 1, 'ef', 'run', 'Endurance', '47 min', '<span class="tag" style="background:#eef1ee;color:var(--mut)">Facultative</span>')
           + jr('Jeu', 3, 'cf', 'fitness', 'Renforcement', '45 min', '<span class="tag" style="background:#eef1ee;color:var(--mut)">Facultatif</span>')
           + jr('Dim', 6, 'sl', 'terrain', 'Sortie longue', '1 h 15 · 100 à 200 m de D+') + '</div>')
    h += '<div class="fr" style="margin-bottom:4px">' + card('<div class="mini" style="margin:0 0 6px"><b style="color:var(--ink)">Semaine chargée</b> · <b style="color:var(--mintT)">Annuler</b></div>' + lst, 'p') + '</div>'
    return B2.doc(h)
def r4b():
    h = title('3', 'Alerte « référence qui expire », sous la semaine')
    h += '<div class="fr" style="margin-bottom:4px">' + card(al('Ta référence expire le 20 juillet', 'Sans sortie longue d\'ici là, la prochaine repartira de <b style="color:var(--ink)">3 h 20</b> au lieu de 4 h 35.'), 'p') + '</div>'
    return B2.doc(h)
def r5():
    h = title('4', 'Alerte « tu as beaucoup couru », sous la semaine')
    h += '<div class="fr" style="margin-bottom:4px">' + card(al('Grosse semaine', '<b style="color:var(--ink)">4 h 10</b> de course, +45 % par rapport à tes 4 dernières semaines (2 h 50). Garde la fin de semaine facile.'), 'p') + '</div>'
    return B2.doc(h)
EXPORT = ['r1b', 'r2b', 'r4b', 'r5']
