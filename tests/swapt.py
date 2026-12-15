from playwright.sync_api import sync_playwright
import json
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2).new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/t.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(2500)
    ev=pg.evaluate
    names="(function(){var g=document.querySelector('.pick').parentNode;return [g.children.length,[].map.call(g.querySelectorAll('.pick span'),function(s){return s.textContent}).join('|')]})()"
    ev("document.querySelectorAll('#theme-seg button')[15].click()");pg.wait_for_timeout(400);print('before',ev(names))
    pg.click('#box-add');pg.wait_for_timeout(400);print('eligible',ev("[].map.call(document.querySelectorAll('#boxadd-grid .pick span'),function(s){return s.textContent}).join('|')"))
    ev("[].filter.call(document.querySelectorAll('#boxadd-grid .pick'),function(b){return b.textContent.indexOf('Rayquaza')>=0})[0].click()");pg.wait_for_timeout(400)
    print('step2',ev("document.getElementById('boxadd-h').textContent"),ev("[].map.call(document.querySelectorAll('#boxadd-grid .pick span'),function(s){return s.textContent}).join('|')"))
    pg.screenshot(path='swap2.png')
    ev("document.querySelectorAll('#boxadd-grid .pick')[7].click()");pg.wait_for_timeout(500);print('after swap',ev(names),'avatar',ev("__T.store().avatar"))
    pg.evaluate_handle("document.getElementById('box-line').parentNode").as_element().screenshot(path='swap3.png')
    pg.wait_for_timeout(1200);pg.reload();pg.wait_for_timeout(2500);print('after reload',ev(names),ev("JSON.stringify(__T.store().box)"))
    # dive with it
    pg.click('#btn-daily');pg.wait_for_timeout(1200)
    if ev("!document.getElementById('lobby').hidden"):
        ev("[].slice.call(document.querySelectorAll('#lobby button')).pop().click()");pg.wait_for_timeout(1500)
    for k in range(7):
        for _ in range(40):
            if ev("__T.hit()")[1]>k:break
            pg.wait_for_timeout(300)
        pg.wait_for_timeout(1500);ev("__T.nx()");pg.wait_for_timeout(1800)
    pg.wait_for_timeout(5000);st=json.loads(ev("JSON.stringify(__T.store())"));print('dive done',st['dailies'][st['mode']]['done'],'box xp',st['boxXp'])
    pg.reload();pg.wait_for_timeout(2500);ev("document.querySelectorAll('#theme-seg button')[15].click()");pg.wait_for_timeout(300)
    pg.click('#box-add');pg.wait_for_timeout(300)
    ev("[].filter.call(document.querySelectorAll('#boxadd-grid .pick'),function(b){return b.textContent.indexOf('(PC)')<0})[0].click()");pg.wait_for_timeout(400)
    ev("[].filter.call(document.querySelectorAll('#boxadd-grid .pick'),function(b){return b.textContent.indexOf('Rayquaza')>=0})[0].click()");pg.wait_for_timeout(500)
    print('modal closed',ev("document.getElementById('boxadd').hidden"))
    print('after swap back',ev(names),ev("JSON.stringify(__T.store().box)"))
    br.close()
print('errs',errs)
