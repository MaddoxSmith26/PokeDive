from playwright.sync_api import sync_playwright
import json,sys,re
OFF=int(sys.argv[1])*3600000
src=open('/tmp/bt/rg2.py').read();SHIM=re.search(r'^SHIM=(.*)$',src,re.M).group(1);SHIM=eval(SHIM)
s=open('/tmp/bt/t.html').read()
s=s.replace("window.__T={","window.__Q={dp:function(d,m){return dailyPrompts(d,m);},all:function(){return NORMALP.concat(GAMEP);},pool:function(p,F){return poolOf(p,F||ALLF);},judge:function(p,r){return judge(p,r,ALLF);},pick:function(m){return pickRun(m,ALLF,Math.random);},pickF:function(m,F){return pickRun(m,F,Math.random);},today:today,alt:function(){return ALT;},avail5:avail5,ALLF:ALLF};window.__T={",1)
open('/tmp/bt/tq.html','w').write(s)
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844});ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/tq.html");pg.wait_for_timeout(2500)
    print('today',pg.evaluate("__Q.today()"))
    r=pg.evaluate(open('/tmp/bt/'+sys.argv[2]).read())
    print(r)
    br.close()
print('errors',errs)
