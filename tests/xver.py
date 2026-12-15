from playwright.sync_api import sync_playwright
import json
S=open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read()
SHIM="(function(){var O=Date,off=%d;function D(){var a=arguments;if(!(this instanceof D))return new O(O.now()+off).toString();if(a.length===0)return new O(O.now()+off);return new (Function.prototype.bind.apply(O,[null].concat([].slice.call(a))))();}D.prototype=O.prototype;D.now=function(){return O.now()+off;};D.parse=O.parse;D.UTC=O.UTC;window.Date=D;})();"
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    # device A: past midnight, upgrades
    a=br.new_context();a.add_init_script(SHIM%(6*3600000));pa=a.new_page();pa.on("pageerror",lambda e:errs.append(str(e)))
    pa.goto("file:///tmp/bt/t.html");pa.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(S));pa.wait_for_timeout(1500);pa.reload();pa.wait_for_timeout(2500)
    up=pa.evaluate("localStorage.getItem('pokedive.v1')");print('A ver',json.loads(up).get('ver'))
    # device B: still before midnight, plain save
    b=br.new_context();pb=b.new_page();pb.on("pageerror",lambda e:errs.append(str(e)))
    pb.goto("file:///tmp/bt/t.html");pb.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(S));pb.wait_for_timeout(1500);pb.reload();pb.wait_for_timeout(2500)
    print('B before midnight, old save: v2',pb.evaluate("document.documentElement.getAttribute('data-v2')"),'ver',pb.evaluate("__T.store().ver"))
    # B receives the upgraded save
    pb.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(up));pb.reload();pb.wait_for_timeout(2500)
    o=json.loads(up);k=list(o['bt']['sx'].items())[:2]
    print('B with upgraded save: v2',pb.evaluate("document.documentElement.getAttribute('data-v2')"),'ver',pb.evaluate("__T.store().ver"),'sx kept',pb.evaluate("JSON.stringify(__T.store().bt.sx)")==json.dumps(o['bt']['sx'],separators=(',',':')),'pc',pb.evaluate("Object.keys(__T.store().bt.own).length"),len(o['bt']['own']))
    br.close()
print('errs',errs)
