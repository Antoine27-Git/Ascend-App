# v98 (D-125) : bilan de phase, les semaines sans course comptent dans les sorties prévues ; la sortie longue à venir est à part
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v98');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
# 8 semaines depuis le 2/11, dont 3 sans aucune course (16/11, 30/11, 14/12) ; 2 sorties longues et 3 endurances courues
SES=[('a','2026-11-08','long',45,3),('b','2026-11-25','ef',35,3),('c','2026-11-11','ef',35,3),('d','2026-12-13','long',80,3),('e','2026-12-09','ef',37,3)]
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{"activities":[]}'));c.route('**/*supabase.co/**',lambda r:r.abort())
    st=state(manques={});st['sessions']=[{'id':i,'date':d,'type':k,'dur':n,'rpe':r} for i,d,k,n,r in SES];st['profile'].update({'planStart':'2026-11-02','planFrom':'2026-11-02','orgs':[],'days':{'run':[0,3],'long':0,'cf':[2,5],'time':{}}})
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-12-23T00:28:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3500)
    card=pg.locator('#view .card',has_text='Bilan de phase et phase suivante').last
    t=card.inner_text();print(t.replace('\n',' | '))
    pg.evaluate("document.querySelectorAll('[id*=splash],[class*=splash]').forEach(x=>x.remove())");pg.wait_for_timeout(200);card.screenshot(path=OUT+'/1-bilan.png')
    chk('semaine 8 sur 8' in t.lower(),'semaine 8 sur 8')
    chk('2 sur 7' in t,'sorties longues : 2 sur 7')
    chk('3 sur 7' in t,'endurances : 3 sur 7 (celle du jour n\'est pas encore due)')
    chk('1 h 20' in t and 'Encore à faire' in t,'plus longue courue, et celle de dimanche à part')
    chk('3 / 10' in t,'effort moyen à la française')
    chk(pg.evaluate('document.documentElement.scrollWidth')<=360,'rien ne dépasse à 360 px')
    pg.evaluate("app.openBilan()");pg.wait_for_timeout(400);f=pg.locator('#sheet').inner_text()
    chk('2 / 7' in f and '3 / 7' in f and '1 h 20' in f,'même compte dans la fenêtre ouverte depuis Profil');pg.screenshot(path=OUT+'/2-fenetre.png');pg.evaluate("app.closeBilan()")
    pg.evaluate("app.go('suivi')");pg.wait_for_timeout(500);s=pg.locator('#view main').inner_text();i=s.find('Tu suis le plan');print(s[i:i+60].replace('\n',' | '))
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
