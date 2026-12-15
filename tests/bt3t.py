from playwright.sync_api import sync_playwright
import json,sys
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
INIT="setInterval(function(){var o=document.getElementById('hatch-ok');if(o&&!o.hidden&&o.offsetParent)o.click();},400);"
errs=[]
def run(pg,kind,plan,shots=None):
    ev=pg.evaluate
    print(kind,'team',ev("__T.startBt('%s')"%kind),'r3',ev("__T.B().r3"),'r2',ev("__T.B().r2"));pg.wait_for_timeout(2500)
    step=0
    for _ in range(140):
        if ev("__T.B().done"):break
        if ev("__T.busy()") or ev("document.getElementById('bt-ans').hidden&&document.getElementById('bt-revive').hidden&&document.getElementById('bt-swp').hidden"):pg.wait_for_timeout(400);continue
        if ev("!document.getElementById('bt-revive').hidden"):pg.click('#bt-rvno');pg.wait_for_timeout(500);continue
        act=plan[step] if step<len(plan) else 'R';step+=1
        st=ev("JSON.stringify({ti:__T.B().ti,oi:__T.B().oi,ohp:__T.B().ohp,hp:__T.B().team.map(function(t){return t.hp}),f:__T.B().team.map(function(t){return t.faint?1:0}),cur:__T.B().cur})")
        if act=='S':
            if ev("document.getElementById('bt-sw').hidden"):act='R'
            else:
                pg.click('#bt-sw');pg.wait_for_timeout(300)
                if shots:pg.screenshot(path=shots+'_sw.png')
                print(' ',st,'SWITCH opts',ev("document.querySelectorAll('#bt-swlist button').length"));ev("document.querySelector('#bt-swlist button').click()");pg.wait_for_timeout(600);continue
        a=ev("__T.q().a");up=a if act=='R' else (not a)
        print(' ',st,act);pg.click('#bt-hi' if up else '#bt-lo');pg.wait_for_timeout(700)
        if shots and act=='W' and step<4:pg.wait_for_timeout(1800);pg.screenshot(path=shots+'_w.png')
    pg.wait_for_timeout(2500)
    print(' end',ev("JSON.stringify({done:__T.B().done,won:__T.B().won,log:__T.B().log.length,sw:__T.B().log.filter(function(l){return l.sw}).length})"),'res visible',ev("!document.getElementById('bt-res').hidden"))
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844},device_scale_factor=2);ctx.add_init_script(INIT)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/t.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(3000)
    run(pg,'free',['R','W','S','R','W','W','R','S','W','W','W','W','W','W','W','W','W','W'],'/tmp/bt/b3')
    pg.reload();pg.wait_for_timeout(2500)
    run(pg,'free',[])   # all right: win
    pg.reload();pg.wait_for_timeout(2500)
    run(pg,'daily',['R','W','R'])  # today's daily: old rules still
    st=json.loads(pg.evaluate("JSON.stringify(__T.store().bt.daily)"));print('daily r3',st.get('r3'),'done',st['done'],'won',st['won'])
    br.close()
print('errs',errs[:5])
