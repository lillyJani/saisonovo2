import json,re
# Aufruf: python3 tools/naehrwerte/build.py <pfad/zu/ciqual.json>
# ciqual.json = aus den offiziellen Ciqual-XML-Dateien (ANSES) extrahierte Werte je Lebensmittel-Code
import sys, os
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
A=json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HIER, 'ciqual.json')))
from map import M
CODE={'mehl':9436,'vollkornmehl':9415,'zucker':31016,'brauner_zucker':31017,'vanillezucker':31044,'honig':31008,'ahornsirup':31034,
'backpulver':11046,'hefe':11010,'staerke':9510,'salz':11017,'gelatine':11007,'kakao':18100,'schokolade':31085,'semmelbroesel':7500,
'griess':9610,'haferflocken':32140,'butter':16414,'margarine':16080,'oel':17130,'milch':19016,'pflanzenmilch':18113,'kokosmilch':18041,
'sahne':19417,'saure_sahne':19431,'joghurt':19723,'quark':19664,'kaese':12099,'mozzarella':19590,'ei':22000,'reis':9100,'nudeln':9810,
'brot':7002,'blaetterteig':23420,'linsen':20359,'kichererbsen':20532,'bohnen_trocken':20524,'erbsen':20084,'mais':20066,'tofu':20904,
'nuesse':15005,'mandeln':15000,'samen':15010,'erdnussbutter':15202,'kokos':15007,'rosinen':13046,'marzipan':15201,'hack':6254,
'rind':6002,'schwein':28302,'gefluegel':36017,'lamm':21502,'speck':28502,'schinken':28803,'wurst':30050,'fisch':26043,'lachs':26036,
'thunfisch':26039,'garnelen':10007,'kartoffel':4003,'suesskartoffel':4101,'zwiebel':20034,'fruehlingszwiebel':11003,'knoblauch':11000,
'lauch':20039,'moehre':20009,'tomate':20385,'tomatenmark':20068,'dosentomaten':20048,'paprika':20087,'zucchini':20020,'aubergine':20053,
'gurke':20019,'kohl':20116,'gruenkohl':20346,'blumenkohl':20016,'brokkoli':20057,'rosenkohl':20058,'spinat':20059,'salat':20031,
'pilze':20056,'sellerie':20055,'kuerbis':20044,'rote_bete':20091,'kohlrabi':20065,'pastinake':20181,'fenchel':20028,'spargel':20282,
'bohnen_gruen':20061,'radieschen':20045,'avocado':13004,'oliven':13032,'chili':20151,'ingwer':11074,'kraeuter':11014,'apfel':13039,
'apfelmus':13038,'birne':13037,'banane':13005,'zitrone':13009,'zitronensaft':2028,'orange':13034,'saft':2070,'beeren':13014,'kirschen':13008,
'ananas':13002,'bruehe':25909,'bruehe_pulver':11041,'sojasauce':11104,'senf':11013,'essig':11018,'ketchup':11008,'mayonnaise':11054,
'wein':5201,'spirituosen':1004,'bier':5000,'currypaste':11005,'pesto':11179,'gewuerz':11015,'wasser':18066}
out=[]
for e in M:
    i,name,muster,_,stueck,el,cup=e
    a=A[str(CODE[i])]
    r=lambda k: round(a.get(k) or 0, 2)
    out.append({'id':i,'name':name,'muster':muster,'ciqual':CODE[i],'ciqualName':a['en'].replace('&apos;',"'"),
                'kcal':r('kcal'),'eiweiss':r('p'),'kh':r('kh'),'fett':r('f'),'bst':r('bst'),'zucker':r('zucker'),'salz':r('salz'),
                **({'stueck':stueck} if stueck is not None else {}),**({'el':el} if el is not None else {}),**({'tasse':cup} if cup is not None else {})})
json.dump({'_quelle':'Ciqual – Table de composition nutritionnelle des aliments, ANSES (Stand 2025-11-03), https://ciqual.anses.fr – Lizenz: Licence Ouverte / Open Licence 2.0 (Etalab)',
 '_hinweis':'Nährwerte je 100 g (kcal; Eiweiß, Kohlenhydrate, Fett, Ballaststoffe, Zucker, Salz in g). „muster“ = Suchmuster (deutsch/englisch) für Rezeptzutaten, „stueck“/„el“/„tasse“ = Gramm pro Stück / Esslöffel / Tasse (cup). Werte sind Näherungen für die Rezeptberechnung.',
 'lebensmittel':out},open(os.path.join(HIER, '..', '..', 'naehrwerte.json'),'w'),ensure_ascii=False,indent=1)
print(len(out))
