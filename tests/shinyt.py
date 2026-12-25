# the shiny switch in the dive box and the star in the PC are one setting per evolution family
from playwright.sync_api import sync_playwright
import json,re
src=open('/tmp/bt/rg2.py').read();OFF=0;SHIM=eval(re.search(r'^SHIM=(.*)$',src,re.M).group(1))
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
s=open('/tmp/bt/t.html').read().replace("window.__T={","window.__D={root:btRoot,fam:btFamily,evo:EVO,show:function(n){show(n);},home:function(){show('start');renderStart();},pc:function(){btBrowse=true;renderPC();},starOf:function(r){var i=btPC().map(function(e){return e.root;}).indexOf(r),c=document.querySelectorAll('.btgrid .mon')[i];return c&&c.querySelector('.star');},starImg:function(r){return this.starOf(r).parentNode.querySelector('img').src;},st:function(r){return [shinyDivers(r).map(function(k){return k+'='+!!store.shinyOn[k];}).join(),btFamily(r).map(function(i){return i+'='+!!store.bt.use[i];}).join(),myShiny()];}};window.__T={",1)
open('/tmp/bt/ts.html','w').write(s);errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844});ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)));ev=pg.evaluate
    def load(T):
        pg.goto("file:///tmp/bt/ts.html");ev("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(T)));pg.reload();pg.wait_for_timeout(2500)
    for av,root in (('ocean:7',7),('forest:133',133)):
        T=json.loads(json.dumps(S));T['theme']=av.split(':')[0];T['avatar']=av;T.setdefault('avatarBy',{})[T['theme']]=av
        T['shinyCount'][av]=3;T['shinyOn']={};T.setdefault('bt',{})['use']={}
        load(T);assert ev("__T.store().avatar")==av
        SW="[].filter.call(document.querySelectorAll('[data-shiny] .switch'),function(b){return b.offsetParent})[0]||document.querySelector('[data-shiny] .switch')"
        def chk(w,want):
            r=ev("__D.st(%d)"%root);ok=all(('=true' if want else '=false') in x for p in r[:2] for x in p.split(',')) and r[2]==want
            print('PASS' if ok else 'FAIL',av,w,'' if ok else r)
        chk('start off',False)
        ev("(%s).click()"%SW);chk('dive box on',True)
        ev("__D.pc()");print('  star lit',ev("__D.starOf(%d).className"%root),ev("__D.starImg(%d)"%root)[-40:])
        pg.reload();pg.wait_for_timeout(2500);chk('after reload',True)
        ev("(%s).click()"%SW);chk('dive box off',False)
        pg.reload();pg.wait_for_timeout(2500);chk('off after reload',False)
        ev("__D.pc();__D.starOf(%d).click()"%root);chk('PC star on',True)
        ev("__D.starOf(%d).click()"%root);chk('PC star off',False)
        T['shinyOn']={av:True};load(T);chk('old save, dive only',True)
    load(S);print('own save loads',ev("Object.keys(__T.store().bt.shl)"),ev("JSON.stringify(__T.store().shinyOn)"))
    br.close()
print('errs',errs)
