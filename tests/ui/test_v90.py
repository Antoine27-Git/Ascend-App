# v90 : alerte « Plan à surveiller » acquittable (décision du 15/10, maquette A)
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v90');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
ST='JSON.parse(localStorage.getItem("trail-state-v1"))'
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{}'))
    c.route('**/*supabase.co/rest/**',lambda r:r.abort());c.route('**/*supabase.co/auth/**',lambda r:r.abort())
    c.add_init_script('if(location.protocol==="file:"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(state(manques={}))),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-11-29T08:00:00+01:00');pg.goto('file://'+ROOT+'/index.html');pg.wait_for_timeout(2500)
    v=pg.locator('#view').inner_text()
    chk('Plan à surveiller' in v and 'J\'ai compris' in v and 'Modifier mes jours' in v,'alerte affichée avec « J\'ai compris » et « Modifier mes jours »')
    chk('H-40' not in v,'plus de code « H-40 » à l\'écran')
    pg.wait_for_timeout(2500);pg.screenshot(path=OUT+'/1-alerte.png')
    pg.locator('#view button',has_text='J\'ai compris').click();pg.wait_for_timeout(500)
    chk('Plan à surveiller' not in pg.locator('#view').inner_text(),'« J\'ai compris » masque l\'alerte')
    chk(bool(pg.evaluate(ST+'.profile.gardeAck')),'acquittement enregistré dans le profil (donc synchronisé)')
    pg.reload();pg.wait_for_timeout(2500)
    chk('Plan à surveiller' not in pg.locator('#view').inner_text(),'toujours masquée après rechargement')
    # la situation change : nouvelles raisons -> l'alerte revient
    pg.evaluate('(()=>{const s=JSON.parse(localStorage.getItem("trail-state-v1"));s.profile.gardeAck="autre";localStorage.setItem("trail-state-v1",JSON.stringify(s));Storage.prototype.setItem=function(){};})()')
    pg.reload();pg.wait_for_timeout(2500)
    chk('Plan à surveiller' in pg.locator('#view').inner_text(),'si les raisons changent, l\'alerte revient')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
