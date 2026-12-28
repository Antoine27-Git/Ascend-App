# v100 (D-127) : retard sur la sortie longue — texte clair, distance de la course, acquittement, retour si le chiffre baisse
import json, os, sys, copy
from playwright.sync_api import sync_playwright
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from state import state, AUTH, APP_URL
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));OUT=os.path.join(ROOT,'captures','ui','v100');os.makedirs(OUT,exist_ok=True)
errs=[];ok=True
def chk(c,m):
    global ok;print(('✓ ' if c else '✗ ')+m);ok=ok and c
SES=[('c','2026-11-11','long',60),('b','2026-11-25','ef',37),('e','2026-12-09','ef',37),('d','2026-12-13','long',80),('f','2026-12-22','ef',37),('g','2026-12-28','ef',37)]
C50={'name':'Trail des coursières 2027','date':'2027-05-08','dist':50,'dplus':1900,'prio':'B'}
def ouvre(b,jour='2026-12-28',races=(C50,),ses=SES,**prof):
    st=state(manques={});st['sessions']=[{'id':i,'date':d,'type':k,'dur':n,'rpe':3} for i,d,k,n in ses]
    st['profile'].update({'planStart':'2026-11-02','planFrom':'2026-11-02','orgs':[],'phaseAck':{},'days':{'run':[0,3],'long':0,'cf':[2,5],'time':{}},'races':list(races)});st['profile'].update(prof)
    c=b.new_context(viewport={'width':360,'height':800},device_scale_factor=2,is_mobile=True,has_touch=True,timezone_id='Europe/Paris',locale='fr-FR')
    c.route('**/functions/v1/**',lambda r:r.fulfill(status=200,content_type='application/json',body='{"activities":[]}'));c.route('**/*supabase.co/**',lambda r:r.abort())
    c.add_init_script('if(location.hostname==="127.0.0.1"&&window.name!=="__test_ini"){window.name="__test_ini";localStorage.setItem("trail-state-v1",%s);localStorage.setItem("trail-auth-v1",%s);}'%(json.dumps(json.dumps(st)),json.dumps(json.dumps(AUTH))))
    pg=c.new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.clock.set_fixed_time(jour+'T18:30:00+01:00');pg.goto(APP_URL);pg.wait_for_timeout(3300)
    pg.evaluate("document.querySelectorAll('[id*=splash],[class*=splash]').forEach(x=>x.remove())");return c,pg
RET=lambda pg:pg.locator('#view .card').filter(has_text='ta plus longue sortie').or_(pg.locator('#view .card').filter(has_text='Ta plus longue sortie avant'))
def lit(pg):return [x.replace('\u202f',' ').replace('\xa0',' ') for x in RET(pg).all_inner_texts()]
ACK='JSON.parse(localStorage.getItem("trail-state-v1")).profile.ecAck'
K='secondaire:2027-05-08'
with sync_playwright() as p:
    b=p.chromium.launch()
    c,pg=ouvre(b);L=lit(pg);t=L[0] if L else '';print(t.replace('\n',' | '))
    chk(len(L)>=1 and t.startswith('Tu as pris du retard pour ton 50 km'),'titre avec la distance de la course')
    chk('Avant ton 50 km, tu devais faire une sortie de' in t and 'Comme tu as manqué des séances, ta plus longue sortie sera de' in t and 'Si tu en manques d\'autres' in t,'texte validé')
    chk('Prochaine sortie longue : dimanche 3 janvier' in t,'prochaine sortie longue datée')
    chk('Écart' not in t and 'plafonne' not in t and 'semaines' not in t,'ancien texte retiré')
    RET(pg).first.screenshot(path=OUT+'/1-retard.png');chk(pg.evaluate('document.documentElement.scrollWidth')<=360,'rien ne dépasse à 360 px')
    n=len(L);RET(pg).first.get_by_text("J'ai compris").click();pg.wait_for_timeout(500);a=pg.evaluate(ACK)
    chk(len(lit(pg))==n-1 and K in a,'« J\'ai compris » masque la carte');at=a[K]['at'];mq=a[K]['mq'];chk(mq>=2,'sorties longues manquées comptées : %s'%mq);c.close()
    c,pg=ouvre(b,ecAck={K:{'at':at,'mq':mq}});chk(not any('50 km' in x for x in lit(pg)),'reste masquée tant que le chiffre ne baisse pas');c.close()
    c,pg=ouvre(b,ecAck={K:{'at':at+5,'mq':mq}});chk(not any('50 km' in x for x in lit(pg)),'5 min de moins : pas de retour');c.close()
    c,pg=ouvre(b,ecAck={K:{'at':at+20,'mq':mq-1}});t=lit(pg)[0];print(t.replace('\n',' | '))
    chk(t.startswith('Ton retard augmente pour ton 50 km') and 'Tu as encore manqué des sorties longues' in t and 'passe de' in t and "N'essaie pas de rattraper" in t and 'dimanche 3 janvier' in t,'le chiffre baisse : la carte revient')
    RET(pg).first.screenshot(path=OUT+'/2-augmente.png');c.close()
    c,pg=ouvre(b,ecAck={K:{'at':at+20,'mq':mq}});chk('encore manqué' not in lit(pg)[0],'baisse sans sortie manquée : on ne l\'accuse pas');c.close()
    # distance adaptée, course-entraînement exclue, objectif principal
    c,pg=ouvre(b,races=(dict(C50,dist=62,dplus=2500),));chk(any('ton 62 km' in x for x in lit(pg)) and not any('50 km' in x for x in lit(pg)),'autre distance : « ton 62 km »');c.close()
    c,pg=ouvre(b,races=(dict(C50,dist=None),));L=lit(pg);chk(all('NaN' not in x and 'null' not in x for x in L),'distance absente : pas de texte cassé');c.close()
    c,pg=ouvre(b,races=(dict(C50,prio='C'),));chk(not any('50 km' in x for x in lit(pg)),'course-entraînement (C) : jamais d\'alerte');c.close()
    c,pg=ouvre(b,races=(),goalDate='2027-05-15',goalDist=80,goalDplus=5000);L=lit(pg);chk(len(L)==1 and 'Tu as pris du retard pour ton 80 km' in L[0],'objectif principal : « ton 80 km »');print(L[0].replace('\n',' | ') if L else '-');chk('pense à décaler' in (L[0] if L else ''),'loin de la cible : conseil de décaler');c.close()
    # coureur sans sortie longue manquée ; date limite passée
    c,pg=ouvre(b,jour='2026-12-28',ses=[],planStart='2026-12-28',planFrom='2026-12-28');L=[x for x in lit(pg) if '50 km' in x];chk(not L or ('Comme tu as manqué' not in L[0] and "Vu le temps qu'il reste" in L[0] and L[0].startswith('Le temps est court pour ton 50 km') and 'retard' not in L[0]),'plan qui démarre : pas de reproche ('+('carte affichée' if L else 'pas de carte')+')');c.close()
    c,pg=ouvre(b,jour='2027-04-28');chk(not any('50 km' in x for x in lit(pg)),'date limite passée : plus d\'alerte pour cette course');c.close()
    b.close()
chk(not errs,'aucune erreur JavaScript '+str(errs))
sys.exit(0 if ok else 1)
