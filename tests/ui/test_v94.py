# v94 : Mes produits dans le module Nutrition (Profil › Tes modules), liste et fiche produit dans leurs propres fenêtres
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v94');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
ST='JSON.parse(localStorage.getItem("trail-state-v1"))'
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{"activities":[]}'))
    c.route('**/*supabase.co/**',lambda r:r.abort())
    st=state(manques={});st['profile'].update(nutriTier='none',fluidTier='high')
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.clock.set_fixed_time('2026-11-29T11:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3000)
    pg.evaluate("app.go('profil')");pg.wait_for_timeout(400)
    pg.evaluate("app.psub('modules')");pg.wait_for_timeout(400)
    pg.locator('.pmod',has_text='Nutrition').locator('.chevb').click();pg.wait_for_timeout(400)
    t=pg.locator('.pmod',has_text='Nutrition').inner_text()
    chk('Ta nutrition au départ : presque rien' in t and 'Transpiration : abondante' in t,'réglages sur deux lignes')
    chk('6 produits' in t and '6 ont des valeurs nutritionnelles moyennes (calculées) · à corriger' in t and 'Saisis les valeurs nutritionnelles indiquées sur l\'étiquette' in t,'section « Mes produits » dans le module Nutrition')
    pg.locator('.pmod',has_text='Nutrition').screenshot(path=OUT+'/1-module.png')
    pg.locator('.prl').click();pg.wait_for_timeout(400)
    chk(pg.locator('#sheet .pli2').count()==6 and pg.locator('#sheet .ppill.moy').count()==6,'liste : 6 produits, pastilles orange (valeur moyenne)')
    pg.screenshot(path=OUT+'/2-liste.png')
    pg.locator('#sheet .pli2',has_text='Compote').click();pg.wait_for_timeout(400)
    chk(pg.locator('#sheet .pty button.on',has_text='Fruit').count()==1 and pg.input_value('#pf_g')=='11','fiche : type Fruit, 11 g')
    pg.fill('#pf_g','13');pg.screenshot(path=OUT+'/3-fiche.png')
    pg.locator('#sheet .savebar button',has_text='Enregistrer').click();pg.wait_for_timeout(400)
    chk(pg.locator('#sheet .pli2',has_text='Compote').locator('.ppill.moy').count()==0 and '13 g' in pg.locator('#sheet .pli2',has_text='Compote').inner_text(),'enregistré : 13 g, plus orange')
    pg.locator('#sheet button',has_text='Ajouter un produit').click();pg.wait_for_timeout(300)
    pg.locator('#sheet .savebar button').click();pg.wait_for_timeout(300)
    chk('Le nom et les glucides sont obligatoires' in pg.locator('#sheet').inner_text(),'produit vide refusé')
    pg.fill('#pf_n','Tailwind');pg.fill('#pf_g','50');pg.fill('#pf_ml','500');pg.locator('#sheet .pty button',has_text='Boisson').click()
    pg.locator('#sheet .savebar button').click();pg.wait_for_timeout(300)
    P=pg.evaluate(ST+'.profile.produits')
    chk(len(P)==7 and P[-1]['n']=='Tailwind' and P[-1]['ty']=='boisson' and P[-1]['ml']==500 and P[1]['g']==13,'nouveau produit enregistré avec son type')
    pg.locator('#sheet .pli2',has_text='Gel').click();pg.wait_for_timeout(300)
    pg.locator('#sheet button',has_text='Supprimer ce produit').click();pg.wait_for_timeout(300)
    chk(pg.locator('#sheet .pli2').count()==6,'« Supprimer ce produit »')
    pg.locator('#sheet .btn.x').click();pg.wait_for_timeout(300)
    t=pg.locator('.pmod',has_text='Nutrition').inner_text()
    chk('6 produits' in t and '4 ont des valeurs' in t,'le module se met à jour (4 à corriger)')
    c.close();b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
