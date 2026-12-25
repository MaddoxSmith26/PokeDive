# EXP from raids, groups and battles, the groups partner picker, and PC card layout (nothing overlaps the sprite)
from playwright.sync_api import sync_playwright
import json,re
src=open('/tmp/bt/rg2.py').read();OFF=0;SHIM=eval(re.search(r'^SHIM=(.*)$',src,re.M).group(1))
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
s=open('/tmp/bt/t.html').read().replace("window.__T={","window.__D={groups:function(){renderGroups();},raid:function(){renderRaid();},pc:function(){openPC(true);},solve:function(m){var r=groupsState(today());r.mistakes=m;r.done=r.won=true;r.solved=[0,1,2,3];groupsReward(r);save();gRender();return r.reward;},part:function(id){store.raidPart=btRoot(id);save();return raidPartnerPick();},xp:function(id){return [store.bt.ev[id]||0,store.bt.sx[btRoot(id)]||0,store.bt.tot[id]||0];},rx:[1,2,4,6,7].map(raidXp),gx:[0,1,2,3].map(groupsXp),evo:function(){B=btSetup('daily',today());B.started=true;store.bt.daily=B;[11,12].forEach(function(i){delete store.bt.own[i];delete store.raidCaught[i];delete store.eggCaught[i];});store.bt.ev[10]=2100;B.team=[10,25,1].map(function(id){return {root:btRoot(id),id:id,sh:false,segs:[{id:id,w:0}],faint:false,evo:false,hp:6};});B.team[0].segs[0].w=2;var e=btMaybeEvolve();B.team[0].segs[1].w=3;var g=btApply();return [e,g,store.bt.ev[10],store.bt.ev[11],store.bt.own[12],store.bt.sx[10]];}};window.__T={",1)
open('/tmp/bt/tx.html','w').write(s);errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2);ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)));ev=pg.evaluate
    T=json.loads(json.dumps(S));T['raidCaught'].update({str(i):1 for i in (150,151,249,250,384,493,888,1007,6,130,143,321,208)})
    T['groups']=None
    pg.goto("file:///tmp/bt/tx.html");ev("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(T)));pg.reload();pg.wait_for_timeout(2500)
    ev("for(var k of [150,249,384,1007,6]){__T.store().bt.shl[k===6?4:k]=1;}")
    print('raid xp',ev("__D.rx"),'groups xp',ev("__D.gx"))
    ev("__D.raid()");pg.wait_for_timeout(600);print('raid note:',ev("document.getElementById('raid-pnote').textContent"))
    ev("__D.groups()");pg.wait_for_timeout(5500);print('groups note:',ev("document.getElementById('g-part').textContent"))
    ev("document.getElementById('g-part').scrollIntoView({block:'end'})");pg.wait_for_timeout(300);pg.screenshot(path='/tmp/bt/xp_groups.png')
    ev("document.getElementById('g-pswap').click()");pg.wait_for_timeout(1500);print('picker title',ev("document.getElementById('bt-title').textContent"))
    ev("document.querySelectorAll('.btgrid .mon')[3].click()");pg.wait_for_timeout(800);print('back on groups',ev("!document.getElementById('s-groups').hidden"),ev("document.getElementById('g-pname').textContent"))
    p=ev("__D.part(4)");print('partner',p,'before',ev("__D.xp(%d)"%p['id']));print('reward',ev("__D.solve(1)")['pg'],'after',ev("__D.xp(%d)"%p['id']))
    pg.wait_for_timeout(500);ev("document.getElementById('g-end').scrollIntoView()");pg.wait_for_timeout(500);pg.screenshot(path='/tmp/bt/xp_gend.png')
    print('mid-battle evolve',json.dumps(ev("__D.evo()")))
    for w in (390,360,320):
        pg.set_viewport_size({"width":w,"height":844});ev("__D.pc()");pg.wait_for_timeout(1800)
        print(w,'overlaps',ev("""(function(){var bad=[];document.querySelectorAll('.btgrid .mon').forEach(function(c){var ks=['.no','.star','.flipb','.lgt','img','b'].map(function(q){var e=c.querySelector(q);if(!e||(!e.textContent&&q!=='img'))return null;var r=document.createRange();r.selectNodeContents(e);var b=q==='img'||q==='.star'||q==='.flipb'?e.getBoundingClientRect():r.getBoundingClientRect();return [q,b];}).filter(Boolean);
        for(var i=0;i<ks.length;i++)for(var j=i+1;j<ks.length;j++){var a=ks[i][1],b=ks[j][1];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)bad.push(c.querySelector('b').textContent+ks[i][0]+ks[j][0]);}
        var cr=c.getBoundingClientRect();ks.forEach(function(k){if(k[1].right>cr.right+1||k[1].left<cr.left-1)bad.push(k[0]+' out');});});return bad.slice(0,8);})()"""))
        if w==390:
            ev("(function(){var g=document.getElementById('bt-grid');g.scrollIntoView();})()");pg.wait_for_timeout(500);ev("[].find.call(document.querySelectorAll('.btgrid .mon'),function(c){return /LEGEND|MYTH/.test(c.textContent)}).scrollIntoView()");pg.wait_for_timeout(1500);pg.screenshot(path='/tmp/bt/xp_pc.png')
    br.close()
print('errs',errs)
