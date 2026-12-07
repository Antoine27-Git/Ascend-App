# v95 : une semaine passée sans aucune course s'affiche « Semaine sans course » avec les séances prévues marquées « Manquée »
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v95');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{"activities":[]}'))
    c.route('**/*supabase.co/**',lambda r:r.abort())
    st=state(manques={});st['sessions']=[s for s in st['sessions'] if not ('2026-11-30'<=s['date']<='2026-12-06')]
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-12-07T08:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3000)
    pg.evaluate("app.go('seances')");pg.wait_for_timeout(400)
    pg.evaluate("app.sweek(-1)");pg.wait_for_timeout(400)
    t=pg.locator('#view main').inner_text()
    chk('Hors de la période du plan' not in t,'plus de « Hors de la période du plan »')
    chk('Semaine sans course' in t and 'Une semaine seule ne fait pas baisser ton volume' in t,'titre et explication')
    chk(pg.locator('#view .pill.red',has_text='Manquée').count()>=2 and 'Sortie longue' in t and 'Endurance' in t,'séances prévues marquées « Manquée » (%d)'%pg.locator('#view .pill.red').count())
    pg.screenshot(path=OUT+'/1-semaine-sans-course.png',full_page=True)
    pg.evaluate("app.sweek(1)");pg.wait_for_timeout(400)
    chk('Semaine sans course' not in pg.locator('#view main').inner_text(),'la semaine en cours reste normale')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
