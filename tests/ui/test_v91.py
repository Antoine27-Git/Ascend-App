# v91 (titres v92 : « Sport · jour ») : accueil réordonné (semaine en haut) et carte « Ma montre » qui dit ce que devient chaque sortie
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v91');os.makedirs(OUT,exist_ok=True)
JOUR='2026-11-29'
errs=[];ok=True;lu=[]
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
ACT={'activities':[
  {'id':'a1','date':JOUR,'type':'Run','name':'Lozanne Course à pied','dur_s':72*60,'dist_m':9800,'dplus':160},
  {'id':'a2','date':'2026-11-25','type':'Run','name':'Lozanne Course à pied','dur_s':19*60,'dist_m':3100},
  {'id':'a3','date':'2026-11-28','type':'Run','name':'Footing du soir','dur_s':30*60,'dist_m':5000},
  {'id':'a4','date':'2026-11-20','type':'Walk','name':'Balade avec le chien','dur_s':50*60,'dist_m':3500}]}
ext=[{'id':'r25','date':'2026-11-25','type':'ef','dur':19,'rpe':3,'ext':'icu:a2'}]
ST='JSON.parse(localStorage.getItem("trail-state-v1"))'
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    def fn(r):
        if 'intervals-activities' in r.request.url:lu.append(r.request.post_data);return r.fulfill(status=200,content_type='application/json',body=json.dumps(ACT))
        r.fulfill(status=200,content_type='application/json',body='{}')
    c.route('**/functions/v1/**',fn)
    c.route('**/*supabase.co/rest/**',lambda r:r.abort());c.route('**/*supabase.co/auth/**',lambda r:r.abort())
    st=state(manques={},extra_sessions=ext)
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time(JOUR+'T11:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(4000)
    chk(any('2026-10-30' in (x or '') for x in lu),'la montre est lue sur 30 jours')
    # ordre de l'accueil
    ordre=pg.evaluate("""(()=>{const m=document.querySelector('#view main');const pos=s=>{const e=m.querySelector(s);return e?Array.from(m.querySelectorAll('*')).indexOf(e):-1;};
      return {sem:pos('.wk'),auj:[...m.querySelectorAll('*')].findIndex(e=>/^AUJOURD/.test((e.textContent||'').trim())&&e.children.length===0),montre:pos('.mwc'),obj:[...m.querySelectorAll('*')].findIndex(e=>/Objectif|J−/.test(e.textContent||'')&&e.children.length===0)};})()""")
    chk(0<=ordre['sem']<ordre['montre'] and ordre['montre']<ordre['obj'],'accueil : semaine, puis ma montre, puis objectif (%s)'%ordre)
    t=pg.locator('.mwc').inner_text()
    chk('SÉANCES PRÉVUES' in t.upper() and 'HORS PLAN' in t.upper(),'deux sections : séances prévues, hors plan')
    chk('À valider' in t and 'ta séance du jour' in t,'sortie du jour : « À valider », reliée à la séance du jour')
    chk('✓ Endurance' in t,'sortie déjà enregistrée : associée à sa séance')
    chk('Course à pied\nsam. 28 nov.' in t and 'À rattacher' in t,'sortie sans séance prévue : « À rattacher »')
    chk('Chercher sur 30 jours' not in t and 'Récupérer mes séances' not in t and 'Actualiser' in t,'un seul lien « Actualiser »')
    pg.locator('.mwc').screenshot(path=OUT+'/1-montre.png')
    pg.screenshot(path=OUT+'/0-accueil.png',full_page=True)
    # ignorer
    pg.locator('.mwc .wl',has_text='ven. 20 nov.').locator('button',has_text='Ignorer').click();pg.wait_for_timeout(400)
    chk('ven. 20 nov.' not in pg.locator('.mwc').inner_text() and '1 sortie ignorée' in pg.locator('.mwc').inner_text(),'« Ignorer » retire la sortie, compteur affiché')
    chk(pg.evaluate(ST+'.profile.wIgn')=={'icu:a4':1},'ignorée gardée dans le profil (synchronisée)')
    pg.locator('.mwc button',has_text='Actualiser').click();pg.wait_for_timeout(1200)
    chk('ven. 20 nov.' not in pg.locator('.mwc').inner_text(),'toujours ignorée après actualisation')
    pg.locator('.mwc .lnk').click();pg.wait_for_timeout(200)
    pg.locator('.mwc button',has_text='Ne plus ignorer').click();pg.wait_for_timeout(300)
    chk('ven. 20 nov.' in pg.locator('.mwc').inner_text() and pg.evaluate(ST+'.profile.wIgn')=={},'« Ne plus ignorer » la remet')
    # valider la sortie du jour
    pg.locator('.mwc .wl',has_text='Aujourd').locator('button',has_text='Valider').click();pg.wait_for_timeout(600)
    chk(pg.locator('#sheet').inner_text().strip()!='','« Valider » ouvre la saisie')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
