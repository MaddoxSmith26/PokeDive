from playwright.sync_api import sync_playwright
from PIL import Image
import json,io
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
for k in ('raid','groups'):S.pop(k,None)
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2).new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/t.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(3000)
    ev=pg.evaluate
    pg.click('#btn-groups');pg.wait_for_timeout(3200)
    print('names',ev("JSON.stringify([].map.call(document.querySelectorAll('#g-grid .gtile'),function(t){var e=t.querySelector('span:not(.blob)');return [e.textContent,e.style.fontSize,Math.round(e.getBoundingClientRect().height),e.scrollWidth<=t.clientWidth]}).filter(function(x){return x[1]||x[2]>14||!x[3]}))"))
    pg.query_selector('#g-grid').screenshot(path='gnames.png')
    ev("document.querySelector('#s-groups [data-home]').click()");pg.wait_for_timeout(400)
    pg.click('#btn-raid');pg.wait_for_timeout(1200)
    print('raid overflow-x',ev("getComputedStyle(document.getElementById('s-raid')).overflowX"),'scrollW',ev("document.getElementById('s-raid').scrollWidth"),'clientW',ev("document.getElementById('s-raid').clientWidth"),'items open',ev("document.getElementById('raid-itemdd').open"))
    pg.focus('#raid-input');pg.wait_for_timeout(700);pg.screenshot(path='raidfocus.png')
    ev("document.querySelector('#s-raid [data-home]').click()");pg.wait_for_timeout(400)
    # climbing scenery with a keyboard-sized gap
    ev("__T.setSkin('flying')");pg.wait_for_timeout(300);pg.click('#btn-free');pg.wait_for_timeout(1200)
    if ev("!document.getElementById('lobby').hidden"):
        ev("[].slice.call(document.querySelectorAll('#lobby button')).pop().click()");pg.wait_for_timeout(1500)
    a=ev("document.getElementById('diver').getBoundingClientRect().bottom")
    ev("document.documentElement.style.setProperty('--kb','336px');window.dispatchEvent(new Event('resize'))");pg.wait_for_timeout(300)
    ev("__T.hit()");pg.wait_for_timeout(1500)
    b=ev("document.getElementById('diver').getBoundingClientRect().bottom");print('diver bottom without / with keyboard gap',round(a),round(b),'(screen 844, keyboard top 508)')
    br.close()
print('errs',errs)
