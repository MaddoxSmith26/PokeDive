# first pass only; inAsk and the ALT line were added by hand afterwards
import json,re
from rank import D,rank
P='../../index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a));s=s.replace(a,b)
fame=''.join('%03x'%r for r in rank);H=json.load(open('hand.json'))
ash=dict(p.rsplit(' ',1) for p in "Pikachu 100, Charizard 93, Butterfree 90, Bulbasaur 85, Squirtle 85, Pidgeot 82, Lapras 67, Bayleef 61, Primeape 60, Greninja 59, Quilava 59, Totodile 58, Infernape 57, Snorlax 57, Sceptile 56, Tauros 56, Muk 55, Heracross 54, Kingler 52, Torterra 51, Pignite 50, Snivy 49, Staraptor 49, Noctowl 48, Talonflame 48, Goodra 47, Oshawott 47, Hawlucha 46, Gible 45, Rowlet 45, Swellow 45, Lycanroc 44, Noivern 44, Gliscor 42, Torracat 42, Unfezant 42, Glalie 41, Buizel 39, Leavanny 37, Torkoal 37, Boldore 36, Donphan 36, Krookodile 36, Scraggy 34, Aipom 33, Meltan 33, Palpitoad 33, Corphish 30, Raticate 30, Beedrill 29, Poipole 29".split(', '))
A={D.index(n)+1:int(v) for n,v in ash.items()}
code='''/* ---------- rankings from RANKON ----------
   FAME8 is each species' place (1 = the first people think of): 65% how often players recall it in a
   name-every-Pokémon quiz with 118,000 plays, 35% popularity polls. HAND8 re-ranks the hand-made lists the same
   way, from recall quizzes on moves, items, Berries and Abilities, and adds answers they were missing.
   Sources and scripts: work/r. Days before RANKON keep the old order. */
var RANKON='2026-12-31',FAME8="'''+fame+'''",ASH8='''+json.dumps(A,separators=(',',':'))+''',HAND8='''+json.dumps(H,ensure_ascii=False,separators=(',',':'))+''';
function rankOn(){return today()>=RANKON;}
ENT.forEach(function(e){e.fame8=(1-(parseInt(FAME8.substr((e.id-1)*3,3),16)-1)/1024)*(e.form?0.6:1);});
function fame8(p,e){return p.id==='v68'&&!e.form&&ASH8[e.id]?1+ASH8[e.id]:e.fame8;}
'''
rep("/* ---------- surprise picks (from 2026-12-05) ----------",code+"\n/* ---------- surprise picks (from 2026-12-05) ----------")
rep("var surp=today()>=SURPON,q5=!!p.alts&&Q5ON(),key=p.id+'|'+fkey(F)+(surp?'|s':'')+(q5?'|5':'');","var surp=today()>=SURPON,q5=!!p.alts&&Q5ON(),r8=rankOn(),key=p.id+'|'+fkey(F)+(surp?'|s':'')+(q5?'|5':'')+(r8?'|8':'');")
rep("  list.sort(function(a,b){return b.fame-a.fame||a.id-b.id;});","  list.sort(function(a,b){return (r8?fame8(p,b)-fame8(p,a):b.fame-a.fame)||a.id-b.id;});")
rep("    if(e.clever&&!e.form)t='C';","    /* from RANKON a joke pick is only Too Clever when plenty of people really do think of it */\n    if(e.clever&&!e.form&&(!r8||q<0.5))t='C';")
rep("base:b,xi:1025+i};","base:b,xi:1025+i};")
# hand lists: parse on demand
i=s.index("ALLP.forEach(function(p){\n  p.list=[];p.map={};p.disp={};");j=s.index("  var hits=p.list.filter",i)
body=s[i+len("ALLP.forEach(function(p){\n"):j]
s=s[:i]+"function readList(p,a){\n"+body.replace("p.a.split('|')","a.split('|')")+"}\nALLP.forEach(function(p){\n  readList(p,p.a);\n"+s[j:]
rep("function matchAnswer(p,raw){\n","/* swaps the hand-made lists to their new ranking once RANKON arrives, also in an app left open overnight */\nvar HAND8IN=false;\nfunction hand8(){\n  if(HAND8IN||!rankOn())return;\n  HAND8IN=true;\n  ALLP.forEach(function(p){if(HAND8[p.q])readList(p,HAND8[p.q]);});\n}\nfunction matchAnswer(p,raw){\n  hand8();\n")
rep("  var mine=given.map(norm),best=[],list=p.list;","  hand8();\n  var mine=given.map(norm),best=[],list=p.list;")
rep("function poolFor(p){\n  var key=p.pk?'dex':p.c;","function poolFor(p){\n  hand8();\n  var key=(p.pk?'dex':p.c)+(HAND8IN?'8':'');")
open(P,'w').write(s)
