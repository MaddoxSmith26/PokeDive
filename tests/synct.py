# account sync against a pretend Firestore: stale devices, lost answers, conflicts, account backups
from playwright.sync_api import sync_playwright
import json,re,urllib.parse
SAVE=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
s=open('/home/claude/pokedive/index.html').read()
s=s.replace("var sceneMode='',RD=null;","var sceneMode='',RD=null;window.__D={login:function(){fbUser={uid:'u1',displayName:'T',email:'',providerData:[],getIdToken:function(){return Promise.resolve('x');}};authSeen=true;return cloudPull();},store:function(){return store;},acct:function(){return ACCT;},touch:function(n){store.exp+=n;save();},push:function(k){return cloudPush(k).catch(function(e){return e.message;});},ok:function(){return cloudOK;},bak:function(){return bakList().map(function(x){return x.label+' '+JSON.parse(x.data).exp;});},backs:function(){$('bak-panel').open=true;renderBak();}};",1)
s=s.replace("var FBCONFIG={","var FBCONFIG={fsBase:'https://fake.test/v1',",1).replace("function fbBoot(){\n","function fbBoot(){return;\n",1)
open('/tmp/bt/sy.html','w').write(s)
DB={'doc':None,'n':0,'days':{}};DROP=[False]
def h(route):
    r=route.request;u=urllib.parse.urlparse(r.url);q=urllib.parse.parse_qs(u.query);H={'Access-Control-Allow-Origin':'*','Access-Control-Allow-Headers':'*','Access-Control-Allow-Methods':'*'}
    if r.method=='OPTIONS':return route.fulfill(status=200,headers=H)
    if '/backups/' in u.path:
        if r.method=='PATCH':DB['days'][u.path.split('/')[-1]]=json.loads(r.post_data)['fields'];return route.fulfill(status=200,headers=H,body='{}')
        return route.fulfill(status=200,headers=H,body=json.dumps({'documents':[{'name':'a/'+k,'fields':v} for k,v in DB['days'].items()]}))
    if r.method=='GET':
        return route.fulfill(status=200,headers=H,body=json.dumps(DB['doc'])) if DB['doc'] else route.fulfill(status=404,headers=H,body='{}')
    ut=q.get('currentDocument.updateTime',[None])[0];ex=q.get('currentDocument.exists',[None])[0]
    if (ex=='false' and DB['doc']) or (ut and (not DB['doc'] or DB['doc']['updateTime']!=ut)) or (not ut and not ex and True):
        DB['rej']=DB.get('rej',0)+1;return route.fulfill(status=400,headers=H,body='{}')
    DB['n']+=1;DB['doc']={'fields':json.loads(r.post_data)['fields'],'updateTime':'t%d'%DB['n']}
    if DROP[0]:return route.abort()
    route.fulfill(status=200,headers=H,body=json.dumps(DB['doc']))
cl=lambda:json.loads(DB['doc']['fields']['data']['stringValue'])['exp']
errs=[]
def ck(n,ok,x=''):print('PASS' if ok else 'FAIL',n,x)
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    def dev(save):
        c=br.new_context(viewport={"width":390,"height":844});c.route('https://fake.test/**',h);p=c.new_page();p.on("pageerror",lambda e:errs.append(str(e)))
        p.goto("file:///tmp/bt/sy.html")
        if save:p.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(save)));p.reload()
        p.wait_for_timeout(1500);p.evaluate("document.getElementById('hatch').hidden=true");return p
    def login(p):
        try:p.evaluate("__D.login()")
        except Exception:pass
        p.wait_for_timeout(1800)
    base=dict(SAVE);base['eggs']=[];E=lambda p:p.evaluate("__D.store().exp")
    A=dev(base);login(A);e0=E(A);ck('first sign-in fills the account',cl()==e0)
    B=dev(None);login(B);login(B);ck('second device loads the account',E(B)==e0)
    A.evaluate("__D.touch(500)");A.evaluate("__D.push(false)");ck('A plays on and saves',cl()==e0+500)
    B.evaluate("__D.touch(1)");m=B.evaluate("__D.push(false)");ck('stale B cannot overwrite the account',cl()==e0+500,m)
    m=B.evaluate("__D.push(true)");ck('stale B cannot overwrite when the page is hidden',cl()==e0+500)
    login(B);ck('B is behind, so it loads the newer save',E(B)==e0+500,E(B)-e0);ck('B keeps its own copy as a backup',any('before loading' in x for x in B.evaluate("__D.bak()")))
    login(B);DROP[0]=True;B.evaluate("__D.touch(20)");B.evaluate("__D.push(true)");DROP[0]=False;B.reload();B.wait_for_timeout(1500);login(B)
    ck('lost answer: no false conflict',B.evaluate("document.getElementById('confirm').hidden") and B.evaluate("__D.ok()") and E(B)==e0+520)
    old=json.loads(json.dumps(base));old['exp']=100;old['played']=1
    f=DB['doc'];f['fields']['data']={'stringValue':json.dumps(old)};f['fields']['updatedAt']={'integerValue':'9999999999999'};f['updateTime']='tX'
    login(A);ck('account went backwards: A asks instead of loading it',not A.evaluate("document.getElementById('confirm').hidden") and E(A)==e0+500,A.evaluate("document.getElementById('confirm-p').textContent"))
    A.evaluate("__D.touch(1)");A.evaluate("__D.push(true)");ck('nothing is written while it asks',cl()==100)
    A.evaluate("document.getElementById('confirm-no').click()");A.wait_for_timeout(1200);ck('choosing This device repairs the account',cl()==e0+501);ck('old account copy kept',any('before this device' in x for x in A.evaluate("__D.bak()")))
    DB['days']['2026-12-26']={'data':{'stringValue':json.dumps(base)},'at':{'integerValue':'1798300000000'}}
    A.evaluate("__D.backs()");A.wait_for_timeout(600);A.evaluate("document.getElementById('s-start').hidden=true;document.getElementById('s-profile').hidden=false;document.getElementById('bak-panel').scrollIntoView()");A.wait_for_timeout(300);A.screenshot(path='/tmp/bt/sy.png')
    print(A.evaluate("document.getElementById('bak-list').innerText"))
    A.evaluate("[].slice.call(document.querySelectorAll('#bak-list .bakrow button')).pop().click()");A.evaluate("document.getElementById('confirm-yes').click()");A.wait_for_timeout(2000);login(A);ck('restore from the account works and syncs',E(A)==e0 and cl()==e0,(E(A)-e0,cl()-e0))
    br.close()
print('errs',errs)
