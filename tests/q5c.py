from playwright.sync_api import sync_playwright
import json,sys,re
src=open('/tmp/bt/rg2.py').read();
SH=re.search(r'^SHIM=(.*)$',src,re.M).group(1)
def build(path,out):
    s=open(path).read()
    H="var sceneMode='',RD=null;window.__Q={dp:function(d,m){return dailyPrompts(d,m);},pick:function(m){return pickRun(m,ALLF,rng('x'));}};"
    t=s.replace("var sceneMode='',RD=null;",H,1);assert t!=s
    open(out,'w').write(re.sub(r"var FBCONFIG=\{.*?\};","var FBCONFIG=null;",t,count=1,flags=re.S))
build('/tmp/index.pre5.html','/tmp/bt/old.html');build('/home/claude/pokedive/index.html','/tmp/bt/new.html')
JS="""(function(){var o={};['2026-11-20','2026-12-04','2026-12-05','2026-12-09','2026-12-14','2026-12-15'].forEach(function(d){['normal','legend'].forEach(function(m){o[d+m]=__Q.dp(d,m).map(function(p){return p.id||p.q;}).join(',');});});o.un=__Q.pick('normal').map(function(p){return p.id||p.q}).join(',');o.ul=__Q.pick('legend').map(function(p){return p.id||p.q}).join(',');return o;})()"""
res={}
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    for off in (0,30):
        for f in ('old','new'):
            ctx=br.new_context();OFF=off*3600000;ctx.add_init_script(eval(SH))
            pg=ctx.new_page();errs=[];pg.on("pageerror",lambda e:errs.append(str(e)))
            pg.goto("file:///tmp/bt/%s.html"%f);pg.wait_for_timeout(2000)
            res[(off,f)]=pg.evaluate(JS);print(off,f,errs);ctx.close()
    br.close()
for off in (0,30):
    a,b=res[(off,'old')],res[(off,'new')]
    for k in a:print(off,k,'SAME' if a[k]==b[k] else 'DIFF')
print(res[(0,'new')]['2026-12-15normal'])
