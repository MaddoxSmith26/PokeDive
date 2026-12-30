# rankings test: arg = old index. Old days score exactly as before, new order from RANKON, no answer lost
from playwright.sync_api import sync_playwright
import re,sys,json,collections
src=open('/tmp/bt/rg2.py').read();SHIM0=re.search(r'^SHIM=(.*)$',src,re.M).group(1)
H="var sceneMode='',RD=null;window.__R={dump:function(){hand();var o={};NORMALP.concat(GAMEP).forEach(function(p,i){var m={};if(p.data){var P=poolOf(p,ALLF);P.list.forEach(function(e){m[e.k+' '+e.name]=P.map[e.k];});for(var b in P.broad)m['b'+b]=P.broad[b].t;}else p.list.forEach(function(a){m[a.name]=a.t;});o[(p.id||'')+'|'+p.q]=[(set7(p)&&avail7(p,ALLF))?set7(p):'',!!p.data,m];});return JSON.stringify(o);},j:function(q,r){var p=NORMALP.concat(GAMEP).filter(function(p){return p.q.indexOf(q)>=0&&set7(p);})[0];return p?JSON.stringify(judge(p,r,ALLF)):'no question';},un:function(){return JSON.stringify(Object.keys(typeof HAND8==='undefined'?{}:HAND8).filter(function(q){return !GAMEP.some(function(p){return p.q===q;});}));}};"
errs=[]
def run(path,off):
    s=open(path).read();h=H.replace('hand();','hand8();' if 'function hand8' in s else '')
    t=s.replace("var sceneMode='',RD=null;",h,1);assert t!=s;open('/tmp/bt/rk.html','w').write(re.sub(r"var FBCONFIG=\{.*?\};","var FBCONFIG=null;",t,count=1,flags=re.S))
    with sync_playwright() as P:
        b=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);c=b.new_context(timezone_id="America/New_York");OFF=off*3600000;c.add_init_script(eval(SHIM0,{'OFF':OFF,'json':json}));p=c.new_page();p.on('pageerror',lambda e:errs.append(str(e)));p.goto('file:///tmp/bt/rk.html');p.wait_for_timeout(1500)
        r=json.loads(p.evaluate('__R.dump()'));x={'day':p.evaluate("new Date().toString()"),'un':p.evaluate('__R.un()') if 1 else ''}
        x['j']=[(q,a,p.evaluate('([a,b])=>__R.j(a,b)',[q,a])) for q,a in(('Name a Berry','Pomeg'),('Name a Berry','oran berry'),('type of Poké Ball','Level Ball'),('Electric-type move','Thunder Cage'),('uses an Evolution Stone','Pikachu'),('Ash','Pikachu'),('healing item','oran berry'),('Name a Fire-type','Ceruledge'),('Name a Bug-type Pokémon','Kakuna'))]
        b.close();return r,x
o0,_=run(sys.argv[1],0);n0,x0=run('/home/claude/pokedive/index.html',0);print(x0['day'],'questions scored differently before the start date:',sum(o0.get(k,[0,0,0])[2]!=n0[k][2] for k in n0),'of',len(n0),'unmatched',x0['un'])
n1,x1=run('/home/claude/pokedive/index.html',72);print(x1['day']);[print(' ',i) for i in x1['j']]
act={k:v for k,v in n1.items() if v[0]};lost=[(k,a) for k in act for a in o0[k][2] if a not in act[k][2]];print('active',len(act),'answers lost',lost[:5],'added',sum(len(act[k][2])-len(o0[k][2]) for k in act))
tot=ch=big=0;C0=collections.Counter();C1=collections.Counter();O='PCTRDS';mv=[]
for k in act:
    for a,t in act[k][2].items():
        u=o0[k][2].get(a);C1[t]+=1
        if u:tot+=1;C0[u]+=1;ch+=u!=t;d=abs(O.index(u)-O.index(t));big+=d>=3
qch=sum(any(o0[k][2].get(a)!=t for a,t in act[k][2].items() if a in o0[k][2]) for k in act)
print('question answers',tot,'changed tier',ch,'moved 3+ tiers',big,'questions touched',qch)
for C in(C0,C1):n=sum(C.values());print({t:round(100*C[t]/n,1) for t in O},'avg',round(sum(C[t]*dict(P=10,C=15,T=30,R=60,D=85,S=100)[t] for t in O)/n,1))
print('empty tiers S or P',[k for k,v in act.items() if 'S' not in v[2].values() or 'P' not in v[2].values()][:8])
def show(q):
    k=[k for k in act if q in k][0];d={}
    for a,t in act[k][2].items():d.setdefault(t,[]).append(a.split(' ',1)[-1] if act[k][1] else a)
    print(k.split('|')[1],{t:d[t][:9] for t in O if t in d})
for q in('Name a Fire-type Pokémon','Name a Bug-type Pokémon','Ash','team Rocket','folklore','baby','only one eye','hold'):
    try:show(q)
    except IndexError:pass
print('errs',errs)
