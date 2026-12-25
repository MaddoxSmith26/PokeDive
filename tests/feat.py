# save reminder, shared/loss EXP, PC filters, groups tile layout
from playwright.sync_api import sync_playwright
import json,re
src=open('/tmp/bt/rg2.py').read();OFF=0;SHIM=eval(re.search(r'^SHIM=(.*)$',src,re.M).group(1))
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
s=open('/tmp/bt/t.html').read().replace("window.__T={","""window.__D={auth:function(){authSeen=true;renderStart();},home:function(){renderStart();},groups:function(){renderGroups();},raid:function(){renderRaid();},pc:function(){openPC(true);},
bt:function(won){B=btSetup('daily',today());B.started=true;store.bt.daily=B;B.team=[4,25,1].map(function(id){return {root:btRoot(id),id:id,sh:false,segs:[{id:id,w:0}],faint:false,evo:false,hp:6};});B.team[0].segs[0].w=4;B.team[1].segs[0].w=2;show('battle');btEnd(won);},
gwrong:function(){var r=groupsState(today()),pz=groupsPuzzle(today());gSel=[pz[0][2][r.mistakes],pz[1][2][0],pz[2][2][0],pz[3][2][0]];gSubmit();},
rwrong:function(){var a=raidAnswer(today()),r=raidState(today()),m=Object.keys(RAIDBY).map(function(k){return RAIDBY[k];}).filter(function(x){return x.id!==a.id&&r.g.indexOf(x.id)<0;})[0];raidGuess(m);return r.g.length;},
rst:function(){return JSON.stringify([raidState(today()).done,raidState(today()).pgain,raidBusy]);},gst:function(){var r=groupsState(today());return JSON.stringify([r.done,r.won,r.pg]);}};window.__T={""",1)
open('/tmp/bt/tf.html','w').write(s);errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2);ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)));ev=pg.evaluate
    tx=lambda i:ev("document.getElementById('%s').textContent"%i);hid=lambda i:ev("document.getElementById('%s').hidden"%i);w=pg.wait_for_timeout
    T=json.loads(json.dumps(S));T['eggs']=[]
    for k in ('groups','raid'):T[k]=None
    pg.goto("file:///tmp/bt/tf.html");print('new player asked?',(ev("__D.auth()"),not hid('confirm'),not hid('saveask'))[1:])
    ev("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(T)));pg.reload();w(2000)
    print('before auth known',not hid('saveask'));ev("__D.auth()");w(300)
    print('popup',not hid('confirm'),tx('confirm-h'),'|',tx('confirm-p'));pg.screenshot(path='/tmp/bt/fa.png')
    ev("document.getElementById('confirm-yes').click()");w(300);print('sign-in opens',not hid('acct'));ev("document.getElementById('acct-close').click()")
    ev("__D.home()");print('second time popup',not hid('confirm'),'card',not hid('saveask'));ev("document.getElementById('saveask').scrollIntoView({block:'center'})");w(400);pg.screenshot(path='/tmp/bt/fb.png')
    ev("document.getElementById('saveask-hide').click()");print('card after Not now',not hid('saveask'))
    # battle
    for won in ('true','false'):
        t0=ev("JSON.stringify([4,25,1].map(function(i){return __T.store().bt.tot[i]||0}))");ev("__D.bt(%s)"%won);w(1500)
        print('battle won',won,'|',ev("[].map.call(document.querySelectorAll('#bt-xp .xr'),function(x){return x.textContent}).join(' || ')"),t0,ev("JSON.stringify([4,25,1].map(function(i){return __T.store().bt.tot[i]||0}))"))
    # groups
    ev("__D.groups()");w(5500)
    print('tile overlap',ev("""[].filter.call(document.querySelectorAll('#g-grid .gtile'),function(t){var i=t.querySelector('img').getBoundingClientRect(),n=t.querySelector('span').getBoundingClientRect(),b=t.getBoundingClientRect();return i.bottom>n.top+.5||i.top<b.top||n.bottom>b.bottom;}).length"""));pg.screenshot(path='/tmp/bt/fc.png')
    for i in range(4):ev("__D.gwrong()");w(1500)
    print('groups lost',ev("__D.gst()"),'|',ev("(document.querySelector('#g-end .pgain')||{}).textContent"))
    ev("__D.raid()");w(500)
    for i in range(6):
        n=ev("__D.rwrong()")
        for _ in range(40):
            w(300)
            if json.loads(ev("__D.rst()"))[2]==False:break
    print('raid lost',n,ev("__D.rst()"),'|',ev("(document.querySelector('#raid-end .pgain')||{}).textContent"),'|',tx('raid-pnote'))
    # PC
    ev("__D.pc()");w(1200);names=lambda n=6:ev("[].slice.call(document.querySelectorAll('.btgrid .mon'),0,%d).map(function(c){return c.querySelector('b').textContent+' ['+(c.querySelector('.tg')||{}).textContent+']'}).join(', ')"%n)
    pg.screenshot(path='/tmp/bt/fd.png');print('all',tx('pcf-n'))
    for k in ('evo','sh','exp','name'):pg.select_option('#pcf-sort',k);print('sort',k,names())
    pg.select_option('#pcf-sort','dex');pg.select_option('#pcf-type',label='Dragon');print('Dragon',tx('pcf-n'),names(12))
    for k in ('evo','sh','nosh','leg'):pg.select_option('#pcf-show',k);print(' +',k,tx('pcf-n'))
    ev("document.getElementById('pcf-x').click()");pg.fill('#pcf-q','char');print('search char',tx('pcf-n'),names(),'focus kept',ev("document.activeElement.id"))
    pg.fill('#pcf-q','zzz');print('none:',tx('bt-grid'));ev("__D.home();__D.pc()");print('reopened',tx('pcf-n'))
    br.close()
print('errs',errs)
