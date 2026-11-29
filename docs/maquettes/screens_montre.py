"""Carte « Ma montre » qui dit ce que devient chaque sortie, et alerte compacte (29/11/2026). python3 render.py screens_montre"""
from screens_renfo import *
import screens_bilan2 as B2
B2.X = B2.X + r"""
.mw .r{display:flex;align-items:center;gap:12px;padding:12px 0;border-top:1px solid var(--line)}
.mw .r:first-of-type{border-top:0}
.mw .ic{width:38px;height:38px;border-radius:12px;flex:none;display:flex;align-items:center;justify-content:center}.mw .ic .mi{width:19px;height:19px}
.mw .ic.ef{background:#dcf7e8;color:#0b8f56}.mw .ic.sl{background:#ffeedd;color:#d1601a}
.mw .tx{flex:1;min-width:0}.mw .tx b{display:block;font-size:15.5px;font-weight:800;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mw .tx .m{font-size:13px;color:var(--mut)}
.mw .st{font-size:13px;font-weight:700;margin-top:3px}
.mw .st.ok{color:var(--mintT)}.mw .st.av{color:#b0761a}.mw .st.ra{color:#c4302b}
.bsm{border-radius:12px;padding:9px 12px;font-weight:800;font-size:14px;white-space:nowrap}
.bsm.p{background:#ecd08f;color:#4a3608}.bsm.g{background:#eef1ee;color:var(--ink)}
.lnk2{text-align:center;font-weight:700;color:var(--mut);font-size:14.5px;margin-top:12px}
.al .bt{display:flex;gap:8px;margin-top:12px}.al .bt div{flex:1;text-align:center;border-radius:14px;padding:11px 4px;font-weight:800;font-size:14.5px;white-space:nowrap}
"""
def ligne(cls, ico, nom, meta, st, stcls, btn=''):
    return ('<div class="r"><span class="ic %s">%s</span><div class="tx"><b>%s</b><div class="m">%s</div><div class="st %s">%s</div></div>%s</div>'
            % (cls, ic(ico), nom, meta, stcls, st, btn))
def m2():
    h = title('2', 'Alerte : boutons sur une seule ligne')
    h += ('<div class="fr" style="margin-bottom:4px">' + card('<div class="al"><div class="h2"><span style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#f5a623;margin-right:8px"></span>Plan à surveiller</div>'
          '<div style="font-size:14.5px;line-height:1.45;margin-top:6px;color:var(--mut)">Moins de 3 jours de course par semaine jusqu\'à ta phase « Endurance musculaire », où tu passes à 3 jours.</div>'
          '<div class="bt"><div style="background:#eef1ee">Modifier mes jours</div><div style="background:#ecd08f;color:#4a3608">J\'ai compris</div></div>'
          '<div class="mini" style="margin-top:8px">Elle ne reviendra que si ta situation change.</div></div>', 'p') + '</div>')
    return B2.doc(h)

def sec(t, n=''):
    return '<div class="k" style="margin:14px 0 2px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);font-weight:800">%s%s</div>' % (t, n)
def carte_montre(court=False):
    prevues = (ligne('sl', 'terrain', 'Lozanne Course à pied', 'Aujourd\'hui · 1 h 12 · 9,8 km · 160 m D+', 'À valider · ta sortie longue du jour', 'av', '<span class="bsm p">Valider</span>')
               + ligne('ef', 'run', 'Lozanne Course à pied', 'Ven. 27 · 35 min · 5,6 km', '✓ Endurance ajoutée, ven. 27', 'ok')
               + ('' if court else ligne('ef', 'run', 'Lozanne Course à pied', 'Mar. 24 · 47 min · 7,4 km', '✓ Endurance, mar. 24', 'ok')))
    hors = (ligne('ef', 'run', 'Footing du soir', 'Sam. 28 · 30 min · 5,0 km', 'À rattacher', 'ra', '<span style="display:flex;flex-direction:column;gap:6px"><span class="bsm g">Enregistrer</span><span class="bsm" style="color:var(--mut);text-align:center">Ignorer</span></span>'))
    return ('<div class="sb"><div class="h2">Ma montre</div><div class="mini">30 derniers jours</div></div><div class="mw">'
            + sec('Séances prévues') + prevues + sec('Hors plan') + hors + '</div>'
            + '<div class="mini" style="margin-top:8px">1 sortie ignorée · <b style="color:var(--mintT)">Afficher</b></div>'
            + '<div class="lnk2">Actualiser</div>')
def m1():
    h = title('1', 'Ma montre : séances prévues, puis hors plan')
    h += '<div class="fr">' + card(carte_montre(), 'p') + '</div>'
    h += ('<div class="mini" style="margin:0 4px 4px">« Valider » : étape 2 de « Valider ma séance ». « Enregistrer » : même saisie, rattachée à une séance de la semaine ou hors plan (elle compte dans ton entraînement). '
          '« Ignorer » : elle ne compte nulle part (marche, test…), gardé en mémoire et synchronisé. Les séances associées : 7 derniers jours ; à rattacher : 30 jours.</div>')
    return B2.doc(h)

def m3():
    h = title('3', 'Accueil : la semaine en haut, les alertes dessous, puis aujourd\'hui, ma montre, l\'objectif')
    wk = ('<div class="sb"><div class="h2">Cette semaine</div><div class="mini"><b style="color:var(--ink)">2/5</b> séances · <b style="color:var(--ink)">66/137</b> min</div></div><div class="wk2">'
          + jour('L', 23, '', '·') + jour('M', 24, 'done', ic('run')) + jour('M', 25, '', '·') + jour('J', 26, '', '·') + jour('V', 27, 'done', ic('run'))
          + jour('S', 28, '', '·') + '<div class="on"><span class="l">D</span><span class="nm">29</span><span class="d sl">' + ic('terrain') + '</span></div></div>')
    h += '<div style="margin:0 4px 10px"><div style="font-size:28px;font-weight:800;letter-spacing:-.02em">Dimanche 29 novembre</div><div class="mini">S4/52 · Reprise</div></div>'
    h += '<div class="fr">' + card(wk, 'p') + '</div>'
    h += ('<div class="fr">' + card('<div class="al"><div class="h2">Séance non saisie</div><div style="font-size:14.5px;margin-top:4px">mer. 25 nov. · Endurance 19 min</div>'
          '<div class="bt"><div style="background:#ecd08f;color:#4a3608">Valider ma séance</div><div style="background:#eef1ee">Manquée</div></div>'
          '<div class="mini" style="margin-top:8px">Sans réponse, l\'app considère un imprévu : le plan continue.</div></div>', 'p') + '</div>')
    h += '<div class="k" style="margin:6px 4px 6px;color:var(--mintT);font-weight:800;letter-spacing:.08em;font-size:13px">AUJOURD\'HUI</div>'
    h += '<div class="fr">' + card('<div class="row" style="gap:12px"><span class="ico sl" style="width:46px;height:46px;border-radius:14px;display:flex;align-items:center;justify-content:center;background:#ffeedd;color:#d1601a">' + ic('terrain') + '</span><div><div class="h2">Sortie longue</div><div class="mini">1 h 10 · 50 à 150 m de D+</div></div></div>', 'p') + '</div>'
    h += '<div class="fr">' + card(carte_montre(True), 'p') + '</div>'
    h += '<div class="fr" style="margin-bottom:4px">' + card('<div class="h2">Objectif Perso 80kms · J−336</div><div class="mini">Jalon : Trail des coursières 2027 · J−160</div>', 'p') + '</div>'
    h += '<div class="mini" style="margin:0 4px">« Plan à surveiller », quand il est affiché, va au même endroit que « Séance non saisie » : sous la semaine.</div>'
    return B2.doc(h)

def m4():
    h = title('5', 'Ma montre : le sport et le jour en titre, au lieu du nom Garmin')
    rows = (sec('Séances prévues') + ligne('sl', 'terrain', 'Course à pied · dim. 29 nov.', '1 h 10 · 10,3 km · 170 m D+', '✓ Sortie longue', 'ok')
            + ligne('ef', 'run', 'Course à pied · ven. 27 nov.', '29 min · 4,3 km · 19 m D+', '✓ Endurance ajoutée', 'ok')
            + sec('Hors plan') + ligne('ef', 'run', 'Marche · sam. 28 nov.', '50 min · 3,5 km', 'À rattacher', 'ra', '<span style="display:flex;flex-direction:column;gap:6px"><span class="bsm g">Enregistrer</span><span class="bsm" style="color:var(--mut);text-align:center">Ignorer</span></span>'))
    h += '<div class="fr" style="margin-bottom:4px">' + card('<div class="sb"><div class="h2">Ma montre</div><div class="mini">30 derniers jours</div></div><div class="mw">' + rows + '</div><div class="lnk2">Actualiser</div>', 'p') + '</div>'
    return B2.doc(h)
EXPORT = ['m1', 'm2', 'm3', 'm4']
