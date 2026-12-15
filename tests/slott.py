from playwright.sync_api import sync_playwright
import json
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
S['box']={'dragon':[{"k":"dragon:pc384","n":"Rayquaza","th":"dragon","line":[384],"rep":"dragon:714"}]}
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2).new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/t.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(2500)
    ev=pg.evaluate
    names="(function(){var g=document.querySelector('.pick').parentNode;return [g.children.length,[].map.call(g.querySelectorAll('.pick span'),function(s){return s.textContent}).join('|')]})()"
    grid="[].map.call(document.querySelectorAll('#boxadd-grid .pick span'),function(s){return s.textContent}).join('|')"
    print('avatar at load',ev("__T.store().avatar"),ev("__T.store().theme"))
    cnt=[]
    for i in range(18):
        ev("document.querySelectorAll('#theme-seg button')[%d].click()"%i);pg.wait_for_timeout(150);cnt.append(ev(names)[0])
    print('counts',cnt)
    ev("document.querySelectorAll('#theme-seg button')[15].click()");pg.wait_for_timeout(300);print('dragon (old swap kept)',ev(names)[1])
    ev("document.querySelectorAll('#theme-seg button')[0].click()");pg.wait_for_timeout(300);print('water',ev(names)[1])
    pg.click('#box-add');pg.wait_for_timeout(400);print('bench',ev(grid));pg.screenshot(path='slot1.png')
    ev("document.querySelectorAll('#boxadd-grid .pick')[2].click()");pg.wait_for_timeout(300);print('step2',ev(grid));pg.screenshot(path='slot2.png')
    ev("document.querySelectorAll('#boxadd-grid .pick')[1].click()");pg.wait_for_timeout(500);print('water after',ev(names)[1],'avatar',ev("__T.store().avatar"))
    pg.click('#box-add');pg.wait_for_timeout(300);print('bench now',ev(grid))
    ev("[].filter.call(document.querySelectorAll('#boxadd-grid .pick'),function(b){return b.textContent.indexOf('(PC)')>=0})[0].click()");pg.wait_for_timeout(300)
    ev("document.querySelectorAll('#boxadd-grid .pick')[7].click()");pg.wait_for_timeout(500);print('water + PC',ev(names))
    pg.evaluate_handle("document.getElementById('box-line').parentNode").as_element().screenshot(path='slot3.png')
    pg.wait_for_timeout(1200);pg.reload();pg.wait_for_timeout(2500);print('reload',ev(names),ev("JSON.stringify(__T.store().slots.ocean)"))
    pg.click('#btn-daily');pg.wait_for_timeout(1200)
    if ev("!document.getElementById('lobby').hidden"):
        ev("[].slice.call(document.querySelectorAll('#lobby button')).pop().click()");pg.wait_for_timeout(1500)
    for k in range(7):
        for _ in range(40):
            if ev("__T.hit()")[1]>k:break
            pg.wait_for_timeout(300)
        pg.wait_for_timeout(1500);ev("__T.nx()");pg.wait_for_timeout(1800)
    pg.wait_for_timeout(5000);st=json.loads(ev("JSON.stringify(__T.store())"));print('dive done',st['dailies'][st['mode']]['done'],'box xp',st['boxXp'])
    pg.reload();pg.wait_for_timeout(2500)
    # swap the PC one out again
    pg.click('#box-add');pg.wait_for_timeout(300);ev("document.querySelectorAll('#boxadd-grid .pick')[0].click()");pg.wait_for_timeout(300);ev("document.querySelectorAll('#boxadd-grid .pick')[7].click()");pg.wait_for_timeout(500)
    print('PC swapped out',ev(names),ev("JSON.stringify(__T.store().box.ocean)"))
    pg.click('#btn-party');pg.wait_for_timeout(500);print('party ok',ev("!document.getElementById('s-party').hidden"))
    br.close()
print('errs',errs)
