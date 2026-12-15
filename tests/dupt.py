from playwright.sync_api import sync_playwright
import json,re
src=open('/tmp/bt/rg2.py').read();OFF=0;SHIM=eval(re.search(r'^SHIM=(.*)$',src,re.M).group(1))
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
s=open('/tmp/bt/t.html').read().replace("window.__T={","window.__D={elig:function(th){return boxEligible(th).map(btName);},pc:function(){return btPC().filter(function(e){return e.root===884||e.root===1;}).map(function(e){return e.root+':'+e.forms.join('/');});},dup:function(id){return btDup(id);},slots:function(th){return lineup(th).map(function(a){return a[1];});}};window.__T={",1)
open('/tmp/bt/td.html','w').write(s)
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844});ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    # a save that already put both Duraludon and Archaludon in the Dragon box, and Archaludon in the Steel box too
    T=dict(S);T['theme']='dragon'
    T['box']={'dragon':[{'k':'dragon:pc884','n':'Duraludon','th':'dragon','line':[884,1018]},{'k':'dragon:pc1018','n':'Archaludon','th':'dragon','line':[884,1018]}],
              'steel':[{'k':'steel:pc1018','n':'Archaludon','th':'steel','line':[884,1018]}]}
    T['slots']={'dragon':['dragon:pc884','dragon:pc1018']}
    T['avatar']='dragon:pc1018';T['avatarBy']=dict(T.get('avatarBy') or {});T['avatarBy']['dragon']='dragon:pc1018'
    pg.goto("file:///tmp/bt/td.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(T)));pg.reload();pg.wait_for_timeout(3000)
    ev=pg.evaluate
    print('dragon box',ev("__D.slots('dragon')"))
    print('saved box',ev("JSON.stringify(__T.store().box)"),'avatar',ev("__T.store().avatar"))
    print('dragon swap list',ev("__D.elig('dragon')"),'| steel swap list',ev("__D.elig('steel')"))
    print('PC entries',ev("__D.pc()"))
    t0=ev("JSON.stringify(__T.store().bt.tot)")
    d=ev("__D.dup(1018)");print('catch Archaludon ->',json.dumps(d))
    print('catch Bulbasaur (not owned?) ->',json.dumps(ev("__D.dup(1)")))
    print('tot before',json.loads(t0).get('884'),json.loads(t0).get('1018'),'after',ev("JSON.stringify([__T.store().bt.tot[884],__T.store().bt.tot[1018]])"))
    # egg hatch of a family you already have
    ev("(function(){var s=__T.store();s.eggs=[{id:884,got:'2026-12-01',shiny:false}];__T.save();})()");pg.reload();pg.wait_for_timeout(3500)
    print('hatch text',ev("document.getElementById('hatch-p').textContent"))
    print('PC entries after hatch',ev("__D.pc()"))
    br.close()
print('errs',errs)
