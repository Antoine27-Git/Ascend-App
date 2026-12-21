# v97 (D-124) : désaccord visible, une seule révision avec la remarque, sortie facile trop haute, nutrition envoyée à l'analyse
import json, os, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v97');os.makedirs(OUT,exist_ok=True)
JOUR='2026-12-13';errs=[];ok=True;env=[];REP=[]
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
ECART={'toi':"Facile, à l'aise.",'donnees':'81 % du temps au-dessus de 155 bpm.'}
A1={'v':2,'interpretation':'Lecture une.','conseil':'Conseil un.','ecart':ECART,'avis':None,'pourquoi':'','texte':'','model':'claude-sonnet-5-6'}
MAINT=dict(A1,avis='maintenu',pourquoi='Aucun fait nouveau.',interpretation='Lecture deux.')
CORR=dict(A1,avis='corrige',pourquoi='Montre mal serrée.',ecart=None,interpretation='Lecture trois.')
def fn(r):
    if 'analyze-session' in r.request.url:
        env.append(json.loads(r.request.post_data));x=REP.pop(0)
        return r.fulfill(status=x[0],content_type='application/json',body=json.dumps(x[1]))
    r.fulfill(status=200,content_type='application/json',body='{"activities":[]}')
def ses(**k):
    s={'id':'x','date':JOUR,'type':'long','dur':80,'rpe':5,'dist':11.7,'dplus':290,'hrAvg':155,'note':"Facile, à l'aise.",
       'hrZ':{'t':[400,300,1200,1300,400,10,0],'b':[140,155,160,165,170,180,200]},'prises':{'d_cp':2},'carbs':22,'gi':2}
    s.update(k);return s
def ouvre(b,s,**prof):
    st=state(manques={},extra_sessions=[s]);st['profile'].update({'planStart':'2026-11-02','planFrom':'2026-11-02','fcMax':200,'fcRepos':50,'orgs':[],'carbStart':35});st['profile'].update(prof)
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/*supabase.co/**',lambda r:r.abort());c.route('**/functions/v1/**',fn)
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.clock.set_fixed_time(JOUR+'T19:00:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3500)
    return c,pg
IA='JSON.parse(localStorage.getItem("trail-state-v1")).sessions.find(x=>x.id==="x").ia'
def fiche(pg):
    pg.locator('nav').get_by_text('Semaine').click();pg.wait_for_timeout(500);pg.locator('.wd:not(.rest)').filter(has_text='Sortie longue').first.click();pg.wait_for_timeout(700)
T=lambda pg:pg.locator('#sheet').inner_text()
def cap(pg,n):
    pg.locator('#sheet h3',has_text="L'analyse").scroll_into_view_if_needed();pg.wait_for_timeout(200);pg.screenshot(path=OUT+'/'+n+'.png')
with sync_playwright() as p:
    b=p.chromium.launch()
    c,pg=ouvre(b,ses());fiche(pg)
    chk('Sortie prévue facile, mais 81 % du temps' in T(pg),'constat : sortie facile trop haute, avec un effort noté 5')
    REP[:]=[(200,A1)];pg.locator('#sheet button',has_text='Analyser la séance').click();pg.wait_for_timeout(900);t=T(pg);cap(pg,'1-premiere')
    n=env[0]['bilan']['nutrition'];chk(env[0]['model']=='claude-sonnet-5-6' and 'precedente' not in env[0],'première analyse : Sonnet 5.6, sans analyse précédente')
    chk(n['reel_gh']==17 and n['cible_gh']>=35 and n['produits']==['2 × Compote'] and n['approx'] is True and n['gene_ventre']=='gênante' and n['entrainement_ventre'] is False,'nutrition envoyée : '+json.dumps(n,ensure_ascii=False))
    chk('Ta perception et les données divergent' in t and 'Ce que disent les données' in t and '81 % du temps au-dessus de 155 bpm.' in t,'désaccord affiché')
    chk("Refaire l'analyse" not in t and 'Revoir avec' not in t,'pas de nouvelle analyse sans remarque')
    pg.locator('#sheet button',has_text='Pas vraiment').click();pg.wait_for_timeout(300)
    pg.locator('#sheet button',has_text='Revoir avec ma remarque').click();pg.wait_for_timeout(400);chk(len(env)==1,'remarque vide : rien n\'est envoyé')
    pg.locator('#iaRem').fill("Pas d'accord, c'était facile");cap(pg,'2-remarque')
    REP[:]=[(502,{'error':'Service injoignable'})];pg.locator('#sheet button',has_text='Revoir avec ma remarque').click();pg.wait_for_timeout(900)
    chk('Service injoignable' in T(pg) and 'Lecture une.' in T(pg) and pg.locator('#sheet button',has_text='Revoir avec ma remarque').count()==1,'erreur du service : révision non consommée, analyse gardée')
    REP[:]=[(200,{'interpretation':'x','conseil':'y'})];pg.locator('#sheet button',has_text='Revoir avec ma remarque').click();pg.wait_for_timeout(900)
    chk('à recoller dans Supabase' in T(pg) and 'Lecture une.' in T(pg),'ancienne fonction Supabase : message clair, révision non consommée')
    REP[:]=[(200,MAINT)];pg.locator('#sheet button',has_text='Revoir avec ma remarque').click();pg.wait_for_timeout(900);t=T(pg);cap(pg,'3a-maintenue')
    e=env[-1];chk(e['remarque']=="Pas d'accord, c'était facile" and e['precedente']['interpretation']=='Lecture une.' and e['precedente']['ecart']==ECART,'révision : remarque et première analyse envoyées')
    chk('Analyse maintenue' in t and 'Aucun fait nouveau.' in t and 'Lecture deux.' in t,'« Analyse maintenue » et sa raison')
    chk('Analyse définitive' in t and 'Pas vraiment' not in t and "Refaire l'analyse" not in t and 'Revoir avec' not in t,'plus aucun bouton : pas de 3e analyse')
    k=len(env);pg.evaluate("app.analyser('x',true)");pg.evaluate("app.analyser('x')");pg.evaluate("app.iaRevoir('x')");pg.wait_for_timeout(400);chk(len(env)==k,'3e analyse refusée aussi par le code')
    ia=pg.evaluate(IA);chk(ia['rev']==1 and ia['com'] and ia['avant']['interp']=='Lecture une.','révision, remarque et première analyse gardées avec la séance')
    chk(pg.evaluate('document.documentElement.scrollWidth')<=360,'rien ne dépasse à 360 px');c.close()
    # information nouvelle
    c,pg=ouvre(b,ses(ia={'v':2,'interp':'Lecture une.','conseil':'C.','ecart':ECART,'perc':"Facile, à l'aise.",'retour':'non','com':'Montre mal serrée'}));fiche(pg)
    REP[:]=[(200,CORR)];pg.locator('#sheet button',has_text='Revoir avec ma remarque').click();pg.wait_for_timeout(900);t=T(pg);cap(pg,'3b-corrigee')
    chk('Analyse corrigée' in t and 'Montre mal serrée.' in t and 'divergent' not in t,'« Analyse corrigée »');c.close()
    # perception modifiée après l'analyse
    c,pg=ouvre(b,ses(ia={'v':2,'interp':'Lecture une.','conseil':'C.','perc':None}));fiche(pg)
    REP[:]=[(200,CORR)];pg.locator('#sheet button',has_text='Revoir avec ma perception').click();pg.wait_for_timeout(900)
    chk(env[-1]['remarque'] is None and env[-1]['bilan']['perception']=="Facile, à l'aise." and 'Analyse définitive' in T(pg),'perception ajoutée après coup : une révision possible');c.close()
    # analyse d'avant la v97
    c,pg=ouvre(b,ses(ia={'interp':'Ancienne lecture.','conseil':'C.','retour':None}));fiche(pg);t=T(pg)
    chk("Refaire l'analyse" in t and 'Pas vraiment' not in t,'ancienne analyse : « Refaire l\'analyse », une fois')
    REP[:]=[(200,A1)];pg.locator('#sheet button',has_text="Refaire l'analyse").click();pg.wait_for_timeout(900);t=T(pg)
    chk('precedente' not in env[-1] and 'Lecture une.' in t and "Refaire l'analyse" not in t and 'Pas vraiment' in t,'ancienne analyse refaite à neuf, puis règle normale');c.close()
    # nutrition non suivie, puis module éteint
    for nom,s,pr in (('nutrition non suivie',ses(nutri='ns'),{}),('module éteint',ses(),{'modules':{'nutrition':False,'strength':True,'injury':False}}),('rien de saisi',ses(prises=None,carbs=None,gi=None),{})):
        c,pg=ouvre(b,s,**pr);fiche(pg);REP[:]=[(200,A1)];pg.locator('#sheet button',has_text='Analyser la séance').click();pg.wait_for_timeout(800);chk(env[-1]['bilan']['nutrition'] is None,nom+' : rien envoyé');c.close()
    b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
