# v92 (D-119) : sport lu sur le type Garmin, modifiable à la main ; alertes « référence qui expire » et « grosse semaine » ;
# cadre de perception qui prend la hauteur du texte
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v92');os.makedirs(OUT,exist_ok=True)
JOUR='2026-11-29'
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
def A(i,d,t,n,m,dist=None):return {'id':i,'date':d,'type':t,'name':n,'dur_s':m*60,'dist_m':dist}
ACT={'activities':[A('b1','2026-11-28','Walk','Sortie course Lozanne',50,3500),A('b2','2026-11-27','TrailRun','Lozanne Trail',40,6000),
  A('b3','2026-11-26','VirtualRun','Tapis',30,5000),A('b4','2026-11-24','Ride','Vélotaf',45,15000),A('b5','2026-11-23','Swim','Piscine',35,1500),
  A('b6','2026-11-22','Hike','Rando',120,8000),A('b7','2026-11-21','WeightTraining','Muscu',40),A('b8','2026-11-20','Yoga','Yoga',30)]}
ST='JSON.parse(localStorage.getItem("trail-state-v1"))'
def ouvre(b,st,act=ACT):
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    def fn(r):
        if 'intervals-activities' in r.request.url:return r.fulfill(status=200,content_type='application/json',body=json.dumps(act))
        r.fulfill(status=200,content_type='application/json',body='{}')
    c.route('**/functions/v1/**',fn)
    c.route('**/*supabase.co/rest/**',lambda r:r.abort());c.route('**/*supabase.co/auth/**',lambda r:r.abort())
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time(JOUR+'T11:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(4000)
    return c,pg
with sync_playwright() as p:
    b=p.chromium.launch()
    # 1. classement par le type Garmin
    c,pg=ouvre(b,state(manques={}))
    t=pg.locator('.mwc').inner_text()
    for lib,m in [('Marche\nsam. 28 nov.','Walk nommée « Sortie course » : Marche (le nom n\'est plus lu)'),('Course à pied\nven. 27 nov.','TrailRun : course à pied'),
                  ('Course à pied\njeu. 26 nov.','VirtualRun (tapis) : course à pied'),('Vélo\nmar. 24 nov.','Ride : vélo'),('Natation\nlun. 23 nov.','Swim : natation'),
                  ('Marche\ndim. 22 nov.','Hike : marche'),('Renforcement\nsam. 21 nov.','WeightTraining : renforcement'),('Autre\nven. 20 nov.','Yoga : autre')]:
        chk(lib in t,m)
    chk(pg.locator('.mwc .wi.sp svg.mi').count()>=4 and pg.locator('.mwc .wi.ot').count()==1,'logos : bleu pour marche, vélo, natation ; gris pour autre')
    pg.locator('.mwc').screenshot(path=OUT+'/1-montre.png')
    # 2. valider une marche, la passer en course à pied
    pg.locator('.mwc .wl',has_text='sam. 28 nov.').locator('button',has_text='Enregistrer').click();pg.wait_for_timeout(700)
    t=pg.locator('#sheet').inner_text()
    chk('Marche · sam. 28 nov.' in t and 'Sortie course Lozanne' in t,'confirmation : « Sport · jour » en titre, nom Garmin dessous')
    chk('lu sur ta montre' in t and 'Hors plan' in t and 'ne compte pas dans ta course' in t,'ligne Sport (lu sur ta montre) ; hors plan')
    pg.screenshot(path=OUT+'/2-confirmation.png')
    pg.locator('#sheet button',has_text='Changer').first.click();pg.wait_for_timeout(400)
    t=pg.locator('#sheet').inner_text()
    chk('Quel sport ?' in t and pg.locator('#sheet .sopt').count()==6 and 'ta montre a lu « Marche »' in t,'« Changer » : la liste des 6 sports')
    pg.screenshot(path=OUT+'/3-choix.png')
    pg.locator('#sheet .sopt',has_text='Course à pied').click();pg.wait_for_timeout(400)
    t=pg.locator('#sheet').inner_text()
    chk('Course à pied · sam. 28 nov.' in t and 'choisi par toi' in t,'sport changé : titre et « choisi par toi »')
    pg.locator('#sheet .rpe button, #sheet [data-k=rpe] button').nth(2).click();pg.wait_for_timeout(200)
    pg.locator('#sheet button',has_text='Valider').last.click();pg.wait_for_timeout(900)
    S=pg.evaluate(ST+'.sessions.find(s=>s.ext==="icu:b1")')
    chk(S and S['type']=='ef' and S.get('spMan')==1,'enregistrée en course à pied (endurance), choix gardé (%s)'%(S and S.get('type')))
    pg.goto(APP_URL);pg.wait_for_timeout(3500)
    chk('Course à pied\nsam. 28 nov.' in pg.locator('.mwc').inner_text(),'la carte montre suit ton choix, pas la montre')
    # 3. saisie à la main : la grille des sports
    pg.evaluate("app.newSession(null,true)");pg.wait_for_timeout(500)
    chk(pg.locator('#sheet .spg button').count()==6 and pg.locator('#sheet .spg button.on',has_text='Course à pied').count()==1,'saisie à la main : 6 sports, course à pied par défaut')
    chk('Type de course' in pg.locator('#sheet').inner_text(),'type de course affiché pour la course à pied')
    pg.locator('#sheet .spg button',has_text='Vélo').click();pg.wait_for_timeout(300)
    chk('Type de course' not in pg.locator('#sheet').inner_text(),'vélo : pas de type de course')
    chk(pg.evaluate("1")==1,'(contrôle)')
    pg.screenshot(path=OUT+'/4-saisie.png')
    c.close()
    # 4. grosse semaine : 4 semaines à 60 min, 160 min cette semaine
    ses=[{'id':'g%d'%i,'date':d,'type':'ef','dur':m,'rpe':3} for i,(d,m) in enumerate([('2026-11-01',60),('2026-11-08',60),('2026-11-15',60),('2026-11-22',60),('2026-11-25',80),('2026-11-27',80)])]
    c,pg=ouvre(b,state(manques={},extra_sessions=ses),{'activities':[]})
    t=pg.locator('#view main').inner_text()
    chk('Grosse semaine' in t and '2 h 40' in t and '+167 %' in t,'« Grosse semaine » : 2 h 40, +167 % par rapport à 1 h')
    pg.locator('.card',has_text='Grosse semaine').screenshot(path=OUT+'/5-grosse.png')
    pg.locator('.card',has_text='Grosse semaine').locator('button',has_text='J\'ai compris').click();pg.wait_for_timeout(400)
    chk('Grosse semaine' not in pg.locator('#view main').inner_text() and pg.evaluate(ST+'.profile.alAck')=={'gros:2026-11-23':1},'« J\'ai compris » la masque (gardé dans le profil)')
    c.close()
    # 5. référence qui expire : 2 h 30 le 4/11, sortie longue suivante le 6/12
    ses=[{'id':'L1','date':'2026-11-04','type':'long','dur':150,'rpe':4},{'id':'e1','date':'2026-11-18','type':'ef','dur':40,'rpe':3}]
    c,pg=ouvre(b,state(manques={},extra_sessions=ses),{'activities':[]})
    t=pg.locator('#view main').inner_text()
    chk('Ta référence expire le' in t and '2 h 30' in t,'« Ta référence expire » affichée (sortie de 2 h 30)')
    pg.locator('.card',has_text='Ta référence expire').screenshot(path=OUT+'/6-reference.png')
    c.close()
    # 6. perception : 4 lignes au départ, plus haute avec un long texte
    long_txt='Jambes lourdes au début. '*12
    c,pg=ouvre(b,state(manques={},extra_sessions=[{'id':'p1','date':'2026-11-27','type':'ef','dur':40,'rpe':3,'note':long_txt}]),{'activities':[]})
    pg.evaluate("app.edit('p1')");pg.wait_for_timeout(500)
    h=pg.evaluate("(()=>{const t=document.querySelector('#sheet textarea.pta');return [t.clientHeight,t.scrollHeight]})()")
    chk(h[0]>=h[1]-4 and h[0]>120,'cadre de perception à la hauteur du texte (%s)'%h)
    pg.evaluate("app.newSession(null,true)");pg.wait_for_timeout(400)
    h0=pg.evaluate("document.querySelector('#sheet textarea.pta').clientHeight")
    chk(h0>=90,'cadre vide : 4 lignes (%s px)'%h0)
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
