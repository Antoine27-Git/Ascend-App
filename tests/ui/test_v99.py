# v99 (D-126) : repères de parole dans la consigne, mêmes mots d'effort à la saisie et dans le bilan
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v99');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
SES=[('a','2026-12-09','ef',35,3),('b','2026-12-13','long',80,5)]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{"activities":[]}'));c.route('**/*supabase.co/**',lambda r:r.abort())
    st=state(manques={});st['sessions']=[{'id':i,'date':d,'type':k,'dur':n,'rpe':r} for i,d,k,n,r in SES];st['profile'].update({'planStart':'2026-11-02','planFrom':'2026-11-02','orgs':[],'days':{'run':[0,3],'long':0,'cf':[2,5],'time':{}}})
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-12-27T09:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3500)
    pg.evaluate("document.querySelectorAll('[id*=splash],[class*=splash]').forEach(x=>x.remove())")
    t=pg.locator('#view').inner_text();chk('phrase entière à voix haute' in t,'accueil : repère de parole sur la sortie longue du jour');pg.screenshot(path=OUT+'/1-accueil.png')
    sc=pg.locator('#view .sc.today').first;pid=sc.get_attribute('onclick').split("'")[1];sc.locator('.ttl').click();pg.wait_for_timeout(500);pg.screenshot(path=OUT+'/2-fiche.png')
    f=pg.evaluate("document.body.innerText");chk('phrase entière à voix haute' in f and 'Départ tranquille' in f,'fiche : repère et départ tranquille')
    chk(pg.evaluate('document.documentElement.scrollWidth')<=360,'rien ne dépasse à 360 px')
    pg.evaluate("id=>app.openSess(id)",pid.replace('2026-12-27','2026-12-13'));pg.wait_for_timeout(600);h=pg.evaluate("document.body.innerText");pg.screenshot(path=OUT+'/3-bilan.png',full_page=True)
    k=h.lower().find('effort ressenti\n');print(pid,'|',h[k:k+40].replace('\n',' | '));chk(k>=0 and '\ndur' in h[k:k+40].lower(),'bilan : effort 5 = « dur », comme à la saisie')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
