# v6: old days unchanged, 120-day repeat check, new prompt judging, groups bank 3 on screen
from playwright.sync_api import sync_playwright
import json,re,sys
OFF=int(sys.argv[1])*3600000 if len(sys.argv)>1 else 0
src=open('/tmp/bt/rg2.py').read();SHIM=eval(re.search(r'^SHIM=(.*)$',src,re.M).group(1))
H="var sceneMode='',RD=null;window.__D={dp:function(d,m){return dailyPrompts(d,m).map(function(p){return p.id||p.q;});},raw:function(d,m){return dailyPrompts(d,m).map(function(p){return [p.id||p.q,group7(p),p.q,p.data?poolOf(p,ALLF).list.length:0,!!p.v6];});},pk:function(m){return pickRun(m,ALLF,rng('x')).map(function(p){return p.id||p.q;});},gp:function(d){return groupsPuzzle(d);},j:function(id,r){var p=NORMALP.concat(GAMEP).filter(function(p){return p.id===id;})[0];return JSON.stringify(judge(p,r,ALLF));},six:function(){return NORMALP.filter(function(p){return p.v6;}).map(function(p){return [p.id,p.s5,p.g5,avail5(p,ALLF)].join(' ');});},groups:function(){renderGroups();},today:today,fin:function(){var r=groupsState(today());r.solved=[0,1,2,3];r.done=true;r.won=true;gRender(false);}};"
def build(path,out):
    s=open(path).read();t=s.replace("var sceneMode='',RD=null;",H,1);assert t!=s
    open(out,'w').write(re.sub(r"var FBCONFIG=\{.*?\};","var FBCONFIG=null;",t,count=1,flags=re.S))
build('/home/claude/pokedive/index.html','/tmp/bt/new.html')
OLD=len(sys.argv)>2
if OLD:build(sys.argv[2],'/tmp/bt/old.html')
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2,timezone_id="America/New_York");ctx.add_init_script(SHIM);pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    JS="""()=>{var o={};for(var i=0;i<40;i++){var d=new Date(Date.UTC(2026,10,20+i)).toISOString().slice(0,10);o[d]=[__D.dp(d,'normal'),__D.dp(d,'legend'),__D.gp(d)];}o.u=[__D.pk('normal'),__D.pk('legend')];return JSON.stringify(o);}"""
    if OLD:
        pg.goto("file:///tmp/bt/old.html");pg.wait_for_timeout(1500);a=json.loads(pg.evaluate(JS))
    pg.goto("file:///tmp/bt/new.html");pg.wait_for_timeout(1500);ev=pg.evaluate;print('today',ev("__D.today()"))
    if OLD:
        b=json.loads(ev(JS));print('changed on or before',max(k for k in a if k!='u'),':',[k for k in a if a[k]!=b[k]])
    print('v6:',ev("__D.six().join(' | ')"))
    for m in('normal','legend'):
        last={};gaps=[];n6=0;cnt={}
        for k in range(134):
            d=ev("(i)=>new Date(Date.UTC(2026,11,16+i)).toISOString().slice(0,10)",k);r=ev("([d,m])=>__D.raw(d,m)",[d,m]);assert len(r)==7 and len({x[0] for x in r})==7
            for x in r:
                if x[0] in last:gaps.append((k-last[x[0]],x[2][:50],d))
                last[x[0]]=k
                if x[4]:n6+=1
                cnt[x[1]]=cnt.get(x[1],0)+1
            if 14<=k<19:print(m,d,[x[2][5:62] for x in r])
        bad=[x for x in last if last[x]>=14 and (x.startswith('nl') or x in('v6red','v6cyn','v6leon','v6kgl','v6jgl','v6ash8','v6hor','v64','v65','v66','v610','v6serena','v6clem') or x.startswith('v6g') or x[:4] in('v6aK','v6aJ','v6aH','v6aS','v6aU','v6aA') or (m=='normal' and (x in('v613','v612','v6hor') or (x.startswith('eg') and x[2:].isdigit()))) or (m=='legend' and x=='bosheep'))];print(m,'wrongly dealt after the change:',bad,'| sheep dealt:',last.get('bosheep'),'hold dealt day:',last.get('v7hold'),__import__('json').dumps(ev("['Cubone','Tinkaton','Gallade'].map(function(n){return __D.j('v7hold',n);})")))
        gaps=[g for g in gaps if g[2]>'2026-12-29'];gaps.sort();print(m,'shortest repeat gaps',gaps[:4],'new-style questions in 120 days',n6,cnt)
    for id,r in(('v68','Pidgeot'),('v68','Mewtwo'),('v60','Ponyta'),('v6gl','x'),('v6kgl','Onix'),('v611','Jigglypuff')):
        try:print(id,r,ev("([a,b])=>__D.j(a,b)",[id,r]))
        except Exception as e:print(id,'-')
    if OFF:
        ev("__D.groups()");pg.wait_for_timeout(5500);pg.screenshot(path='/tmp/bt/v6a.png');ev("__D.fin()");pg.wait_for_timeout(700);pg.screenshot(path='/tmp/bt/v6b.png')
        print('widest names',ev("(function(){var b=document.querySelector('.gbar b');if(!b)return 'none';var o=[];GN.forEach(function(n){b.textContent=n;if(b.scrollWidth>b.clientWidth+1)o.push(n);});return JSON.stringify([o,b.clientWidth]);})()".replace('GN',"(function(){var s={};for(var i=0;i<120;i++)__D.gp(new Date(Date.UTC(2026,11,27+i)).toISOString().slice(0,10)).forEach(function(g){s[g[1]]=1;});return Object.keys(s);})()")))
    br.close()
print('errs',errs)
