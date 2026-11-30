# v93 (D-120, D-104) : produits habituels, saisie par compteurs, fiche « À emporter », entraînement du ventre
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v93');os.makedirs(OUT,exist_ok=True)
JOUR='2026-11-29'
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
ST='JSON.parse(localStorage.getItem("trail-state-v1"))'
PRODS=[{'id':'cp','n':'Compote','u':'gourde de 90 g','g':13},{'id':'pf','n':'Pâte de fruits','u':'à l\'unité','g':10},
       {'id':'ba','n':'Barre','u':'barre de 40 g','g':28,'p':6},{'id':'bo','n':'Boisson d\'effort','u':'flasque','g':35,'ml':500}]
def ouvre(b,st):
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{"activities":[]}'))
    c.route('**/*supabase.co/**',lambda r:r.abort())
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time(JOUR+'T11:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3500)
    return c,pg
def avec(st,**k):
    st['profile'].update(k);return st
with sync_playwright() as p:
    b=p.chromium.launch()
    # 1. Profil › Nutrition : ajouter deux produits
    c,pg=ouvre(b,state(manques={}))
    pg.evaluate("app.editSec('nutrition')");pg.wait_for_timeout(500)
    t=pg.locator('#sheet').inner_text()
    chk('Mes produits' in t and pg.locator('#sheet .spl .prow').count()==6,'Profil › Nutrition : liste de base de 6 produits')
    chk('≈ : valeur moyenne du commerce' in t and t.count('≈ ')>=6,'une ligne explique « ≈ » ; chaque produit de base marqué ≈')
    pg.locator('#sheet .prow',has_text='Compote').locator('button',has_text='Modifier').click();pg.wait_for_timeout(300)
    pg.fill('#pf_g','13');pg.locator('#sheet button',has_text='Valider le produit').click();pg.wait_for_timeout(300)
    chk(pg.locator('#sheet .prow',has_text='Compote').inner_text().count('≈')==0,'compote corrigée : elle n\'est plus « valeur moyenne »')
    for n,u,g,pr,ml in [('Barre','barre de 40 g','28','6',''),('Boisson d\'effort','flasque','35','','500')]:
        pg.locator('#sheet button',has_text='Ajouter un produit').click();pg.wait_for_timeout(300)
        pg.fill('#pf_n',n);pg.fill('#pf_u',u);pg.fill('#pf_g',g);pg.fill('#pf_p',pr);pg.fill('#pf_ml',ml)
        pg.locator('#sheet button',has_text='Valider le produit').click();pg.wait_for_timeout(300)
    t=pg.locator('#sheet').inner_text()
    chk('28 g glucides · 6 g protéines' in t and '35 g glucides · 500 ml' in t,'les deux produits s\'affichent avec leur composition')
    pg.locator('#sheet button',has_text='Ajouter un produit').click();pg.wait_for_timeout(200)
    pg.locator('#sheet button',has_text='Valider le produit').click();pg.wait_for_timeout(200)
    chk('Le nom et les glucides sont obligatoires' in pg.locator('#sheet').inner_text(),'produit vide refusé, avec un message')
    pg.locator('#sheet button',has_text='Annuler').first.click();pg.wait_for_timeout(200)
    pg.screenshot(path=OUT+'/1-produits.png')
    pg.locator('#sheet button',has_text='Enregistrer').last.click();pg.wait_for_timeout(500)
    if pg.locator('#sheet button',has_text='Confirmer').count():pg.locator('#sheet button',has_text='Confirmer').click();pg.wait_for_timeout(400)
    P=pg.evaluate(ST+'.profile.produits')
    chk(P and len(P)==8 and P[1]['g']==13 and not P[1].get('moy') and P[0].get('moy')==1 and P[6]['g']==28 and P[6]['p']==6 and P[7]['ml']==500,'enregistrés dans le profil : liste de base + 2 ajoutés')
    c.close()
    # 2. saisie par compteurs
    st=avec(state(manques={},extra_sessions=[{'id':'n1','date':'2026-11-28','type':'long','dur':160,'rpe':4}]),produits=PRODS,carbStart=35)
    c,pg=ouvre(b,st)
    pg.evaluate("app.edit('n1')");pg.wait_for_timeout(500)
    chk(pg.locator('#sheet .ctr').count()==0 and pg.locator('#sheet .psel select').count()==1,'rien de prévu : liste vide et menu « + Ajouter un produit »')
    for v in ['cp','pf','ba','bo']:
        pg.select_option('#sheet .psel select',v);pg.wait_for_timeout(250)
    chk(pg.locator('#sheet .ctr').count()==4,'4 produits ajoutés depuis la liste déroulante')
    def plus(n,k):
        for _ in range(k):pg.locator('#sheet .prow',has_text=n).locator('button.p').click();pg.wait_for_timeout(120)
    plus('Compote',1);plus('Boisson',1)
    t=pg.locator('#sheet .rvc').inner_text()
    chk('50 g/h' in t and '/ 35 cible' in t and '380 ml/h' in t and 'Repère seulement' in t and 'utile au-delà de 4 h' in t,'réel / cible : 50 g/h / 35, 380 ml/h, protéines sans cible (%s)'%t.replace('\n',' '))
    pg.locator('#sheet .prow',has_text='Compote').locator('button',has_text='−').click();pg.wait_for_timeout(150)
    chk('45 g/h' in pg.locator('#sheet .rvc').inner_text(),'« − » retire une compote : 45 g/h')
    pg.select_option('#sheet .psel select','_new');pg.wait_for_timeout(300)
    pg.fill('#pf_n','Barre Overstim');pg.fill('#pf_g','25');pg.fill('#pf_p','3')
    pg.locator('#sheet button',has_text='Valider le produit').click();pg.wait_for_timeout(300)
    chk(pg.locator('#sheet .prow',has_text='Barre Overstim').count()==1 and len(pg.evaluate(ST+'.profile.produits'))==5,'« Nouveau produit… » : créé dans ton profil et compté une fois')
    pg.locator('#sheet .prow',has_text='Barre Overstim').locator('button',has_text='−').click();pg.wait_for_timeout(150)
    pg.screenshot(path=OUT+'/2-saisie.png',full_page=True)
    pg.locator('#sheet button',has_text='Enregistrer').last.click();pg.wait_for_timeout(700)
    S=pg.evaluate(ST+'.sessions.find(s=>s.id==="n1")')
    chk(S['carbs']==121 and S['fluids']==1000 and S['prot']==6 and S['prises']['cp']==1,'enregistrée : 121 g, 1000 ml, 6 g, détail des produits')
    c.close()
    # 2b. sans liste personnelle : liste de base, avertissements
    c,pg=ouvre(b,state(manques={},extra_sessions=[{'id':'n2','date':'2026-11-28','type':'long','dur':160,'rpe':4}]))
    pg.evaluate("app.edit('n2')");pg.wait_for_timeout(500)
    chk('Tes produits sont en valeurs moyennes' not in pg.locator('#view').inner_text(),'pas d\'alerte tant qu\'aucune séance n\'est comptée avec une valeur moyenne')
    pg.select_option('#sheet .psel select','d_cp');pg.wait_for_timeout(300)
    chk('≈ : valeur moyenne, à préciser' in pg.locator('#sheet .rvc').inner_text(),'saisie : une ligne discrète si un produit compté est une valeur moyenne')
    pg.locator('#sheet button',has_text='Enregistrer').last.click();pg.wait_for_timeout(700)
    if pg.locator('#sheet button',has_text='Fermer').count():pg.evaluate("app.close()")
    pg.goto(APP_URL);pg.wait_for_timeout(3000)
    chk('Tes produits sont en valeurs moyennes' in pg.locator('#view').inner_text(),'accueil : une alerte une fois la séance enregistrée')
    c0=pg.locator('.card',has_text='Tes produits sont en valeurs moyennes');c0.scroll_into_view_if_needed();pg.evaluate('window.scrollBy(0,120)');pg.wait_for_timeout(200);c0.screenshot(path=OUT+'/5-alerte.png')
    pg.locator('.card',has_text='Tes produits sont en valeurs moyennes').locator('button',has_text='Plus tard').click();pg.wait_for_timeout(400)
    chk('Tes produits sont en valeurs moyennes' not in pg.locator('#view').inner_text(),'« Plus tard » la masque')
    c.close()
    # 3. fiche « À emporter » (sortie longue de 2 h 40 prévue) ; 4. entraînement du ventre (endurance d'1 h 05, 9 semaines avant le 50 km)
    st=avec(state(manques={}),produits=PRODS,carbStart=41,races=[{'id':'r1','name':'50 km','date':'2027-01-31','dist':50,'dplus':1900,'prio':'A'}])
    st['plan']=[{'id':'pl1','date':'2026-12-06','type':'long','dur':160,'title':'Sortie longue'},{'id':'pe1','date':'2026-12-02','type':'ef','dur':65,'title':'Endurance'},
                {'id':'pl2','date':'2026-12-05','type':'long','dur':270,'title':'Sortie longue'}]
    c,pg=ouvre(b,st)
    pg.evaluate("app.openSess('pl1')");pg.wait_for_timeout(600)
    t=pg.locator('#sheet').inner_text()
    chk('À emporter · 2 h 40' in t and 'Boisson d\'effort' in t and '3 flasques' in t,'fiche : « À emporter » avec tes produits (3 flasques)')
    chk('g/h (ta cible)' in t and '1,5 L + 0,6 L = 2,1 L' in t and 'À boire' in t and 'ml/h, à ajuster selon ta soif' in t and 'Bois quand tu as soif' in t and 'Commence tôt' in t,'calcul en petit (glucides = ta cible, total à boire) et conseils simples')
    chk('Mélange les sucres' not in t and 'Ajoute du salé' not in t and 'Entraînement du ventre' not in t,'ni « mélange », ni « salé », ni « ventre » sur une sortie longue de 2 h 40 à 41 g/h')
    pg.screenshot(path=OUT+'/3-fiche.png',full_page=True)
    pg.evaluate("app.close()");pg.wait_for_timeout(300)
    pg.evaluate("app.newSession('pl1',true)");pg.wait_for_timeout(600)
    chk('Prérempli avec ce qui était prévu' in pg.locator('#sheet').inner_text() and pg.locator('#sheet .ctr').count()>=1 and '3' in pg.locator('#sheet .prow',has_text='Boisson').inner_text(),'saisie d\'une séance prévue : préremplie avec « À emporter »')
    pg.evaluate("app.close()");pg.wait_for_timeout(300)
    pg.evaluate("app.openSess('pl2')");pg.wait_for_timeout(600)
    t=pg.locator('#sheet').inner_text()
    chk('Ajoute du salé' in t and 'Barre' in t,'sortie de 4 h 30 : « Ajoute du salé », une barre (protéines) dans le sac')
    pg.evaluate("app.close()");pg.wait_for_timeout(300)
    pg.evaluate("app.openSess('pe1')");pg.wait_for_timeout(600)
    t=pg.locator('#sheet').inner_text()
    chk('Entraînement du ventre' in t and 'habituer ton ventre' in t,'endurance d\'1 h 05 dans les 10 semaines : « Entraînement du ventre »')
    pg.screenshot(path=OUT+'/4-ventre.png',full_page=True)
    c.close()
    st=avec(state(manques={}),produits=PRODS,carbStart=41,races=[{'id':'r1','name':'50 km','date':'2027-05-08','dist':50,'dplus':1900,'prio':'A'}])
    st['plan']=[{'id':'pe1','date':'2026-12-02','type':'ef','dur':65,'title':'Endurance'}]
    c,pg=ouvre(b,st)
    pg.evaluate("app.openSess('pe1')");pg.wait_for_timeout(600)
    chk('Entraînement du ventre' not in pg.locator('#sheet').inner_text(),'hors des 10 semaines : pas de mention')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
