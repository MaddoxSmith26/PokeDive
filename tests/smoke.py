from playwright.sync_api import sync_playwright
import json
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
INIT="setInterval(function(){var o=document.getElementById('hatch-ok');if(o&&!o.hidden&&o.offsetParent)o.click();},400);"
errs=[]
def vis(pg):return pg.evaluate("[].slice.call(document.querySelectorAll('.screen')).filter(function(s){return !s.hidden}).map(function(s){return s.id}).join()")
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844});ctx.add_init_script(INIT)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/"+__import__("sys").argv[1]+"");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(3000)
    ev=pg.evaluate
    print('ver',ev("__T.store().ver"),'pc',ev("Object.keys(__T.store().bt.own).length"),'sceneries',ev("document.querySelectorAll('#theme-seg button').length"))
    n=ev("document.querySelectorAll('#theme-seg button').length")
    for i in range(n):
        ev("document.querySelectorAll('#theme-seg button')[%d].click()"%i);pg.wait_for_timeout(250)
    print('themes clicked',n,'errs so far',len(errs))
    ev("document.querySelectorAll('#theme-seg button')[0].click()");pg.wait_for_timeout(300)
    pg.click('#btn-daily');pg.wait_for_timeout(1200)
    if ev("!document.getElementById('lobby').hidden"):
        ev("[].slice.call(document.querySelectorAll('#lobby button')).pop().click()");pg.wait_for_timeout(1500)
    print('dive screen',vis(pg))
    for k in range(7):
        for _ in range(40):
            if ev("__T.hit()")[0]!='ask' and ev("__T.hit()")[1]>k:break
            pg.wait_for_timeout(300)
        pg.wait_for_timeout(1500);ev("__T.nx()");pg.wait_for_timeout(1800)
    pg.wait_for_timeout(5000);st=json.loads(ev("JSON.stringify(__T.store())"))
    print('after dive',vis(pg),'daily done',st['dailies'][st['mode']]['done'],'box',st.get('boxXp'),'tot keys',len(st['bt'].get('tot',{})),'ev',sorted(st['bt']['ev'].items())[:4])
    ev("var b=document.querySelector('.screen:not([hidden]) [data-home]');if(b)b.click()");pg.wait_for_timeout(800)
    if vis(pg)!='s-start':pg.reload();pg.wait_for_timeout(2500)
    # battle
    pg.click('#btn-battle');pg.wait_for_timeout(600);print('battle',vis(pg))
    ev("var x=document.querySelector('#s-battle .sq');if(x)x.click()");pg.wait_for_timeout(400)
    # profile, dex, stats, party
    ev("document.getElementById('gear')&&document.getElementById('gear').click()");pg.wait_for_timeout(500);print('profile',vis(pg))
    for b in ('btn-dex','btn-badges'):
        if pg.query_selector('#'+b) and ev("document.getElementById('%s').offsetParent!==null"%b):
            pg.click('#'+b);pg.wait_for_timeout(500);print(b,vis(pg));ev("var x=document.querySelector('.screen:not([hidden]) [data-home]');if(x)x.click()");pg.wait_for_timeout(400);ev("document.getElementById('gear')&&document.getElementById('gear').click()");pg.wait_for_timeout(300)
    ev("var x=document.querySelector('.screen:not([hidden]) [data-home]');if(x)x.click()");pg.wait_for_timeout(400)
    pg.click('#btn-party');pg.wait_for_timeout(500);print('party',vis(pg))
    br.close()
print('errs',errs[:5])
