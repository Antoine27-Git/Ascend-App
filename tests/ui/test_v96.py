# v96 : validation d'une séance — bouton tout en bas (non collé), effort ressenti obligatoire
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v96');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
ACT={'activities':[{'id':'z1','date':'2026-11-27','type':'Run','name':'Footing','dur_s':2700,'dist_m':7000}]}
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/*supabase.co/**',lambda r:r.abort())
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body=json.dumps(ACT)))
    st=state(manques={})
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-11-29T11:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3500)
    pg.evaluate("app.addWatch('icu:z1')");pg.wait_for_timeout(700)
    bt=pg.locator('#saveBtn')
    chk(bt.inner_text()=='Note ton effort ressenti','bouton : « Note ton effort ressenti » tant que l\'effort manque')
    chk(pg.evaluate("getComputedStyle(document.querySelector('.savebar')).position")=='static','bouton tout en bas, pas collé à l\'écran')
    n0=pg.evaluate('JSON.parse(localStorage.getItem("trail-state-v1")).sessions.length')
    bt.click();pg.wait_for_timeout(600)
    chk(pg.evaluate('JSON.parse(localStorage.getItem("trail-state-v1")).sessions.length')==n0,'appui sans effort : rien n\'est enregistré')
    pg.screenshot(path=OUT+'/1-effort-manquant.png')
    pg.locator('#rpeBloc .chip').nth(2).click();pg.wait_for_timeout(200)
    chk(bt.inner_text()=='Valider','effort noté : « Valider »')
    bt.click();pg.wait_for_timeout(900)
    chk(pg.evaluate('JSON.parse(localStorage.getItem("trail-state-v1")).sessions.length')==n0+1,'séance enregistrée')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
