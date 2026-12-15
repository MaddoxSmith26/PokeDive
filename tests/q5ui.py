from playwright.sync_api import sync_playwright
import json,sys,re
OFF=30*3600000
src=open('/tmp/bt/rg2.py').read();SHIM=eval(re.search(r'^SHIM=(.*)$',src,re.M).group(1))
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
s=open('/tmp/bt/t.html').read()
s=s.replace("window.__T={","window.__Q={cur:function(){return run?run.prompts[run.res.length]:null;},run:function(){return run;},state:function(){return state;},best:function(broad){var p=run.prompts[run.res.length];if(!p.data)return p.list[0];var P=poolOf(p,run.F);if(broad){var k=Object.keys(P.broad)[0];if(k)return SPE[+k.slice(1)].name;}return P.list[P.list.length-1].name;},setMode:function(m){store.mode=m;save();},start:function(){startDaily({});}};window.__T={",1)
open('/tmp/bt/tq.html','w').write(s)
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844});ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)));pg.on("console",lambda m:errs.append('console:'+m.text) if m.type=='error' and 'net::' not in m.text and 'Failed to load' not in m.text else None)
    pg.goto("file:///tmp/bt/tq.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.reload();pg.wait_for_timeout(2500)
    for mode in ('normal','legend'):
        pg.evaluate("__Q.setMode('%s')"%mode);pg.reload();pg.wait_for_timeout(2500)
        exp0=pg.evaluate("JSON.stringify(__T.store()).length")
        pg.evaluate("__Q.start()");pg.wait_for_timeout(1500)
        for i in range(7):
            for _ in range(40):
                if pg.evaluate("__Q.state()")=='ask':break
                pg.wait_for_timeout(250)
            q=pg.evaluate("__Q.cur().q");cat=pg.inner_text('#cat-name')
            ans=pg.evaluate("__Q.best(%s)"%('true' if i%2 else 'false'))
            pg.fill('#answer',ans);pg.press('#answer','Enter');pg.wait_for_timeout(500)
            r=pg.evaluate("(function(){var r=__Q.run().res;return r[r.length-1];})()")
            via=pg.evaluate("(function(){var v=document.querySelector('.reveal .via');return v?v.textContent:'';})()")
            print(mode,i,'|',cat,'|',q[:70],'|',ans,'->',r.get('t'),r.get('a'),via[:40])
            if i==2:pg.screenshot(path='/tmp/bt/q5_%s.png'%mode)
            pg.press('#answer','Enter');pg.wait_for_timeout(700)
        pg.wait_for_timeout(2500)
        print(mode,'done',pg.evaluate("(function(){var s=__T.store();var d=s.daily||s.d;return JSON.stringify(Object.keys(s)).slice(0,200);})()"))
        pg.screenshot(path='/tmp/bt/q5_%s_end.png'%mode)
    br.close()
print('errors',errs)
