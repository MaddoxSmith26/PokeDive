from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw,ImageFont
import json,io,sys
OFF=int(sys.argv[1])*3600000;TAG=sys.argv[2]
S=json.loads(open('/mnt/user-data/uploads/5ee74f6f-dailydex-save-2026-12-14.json').read())
for k in ('raid','groups'):S.pop(k,None)
SHIM="(function(){var O=Date,off=%d;function D(){var a=arguments;if(!(this instanceof D))return new O(O.now()+off).toString();if(a.length===0)return new O(O.now()+off);return new (Function.prototype.bind.apply(O,[null].concat([].slice.call(a))))();}D.prototype=O.prototype;D.now=function(){return O.now()+off;};D.parse=O.parse;D.UTC=O.UTC;window.Date=D;})();setInterval(function(){var o=document.getElementById('hatch-ok');if(o&&!o.hidden&&o.offsetParent)o.click();},400);"%OFF
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
def sheet(tiles,path,cols):
    w,h=tiles[0][1].size;rows=(len(tiles)+cols-1)//cols
    c=Image.new('RGB',(cols*(w+8)+8,rows*(h+30)+8),(240,242,246));d=ImageDraw.Draw(c)
    for i,(lab,im) in enumerate(tiles):
        x=8+(i%cols)*(w+8);y=6+(i//cols)*(h+30);d.text((x,y),lab,fill=(20,30,40),font=F);c.paste(im,(x,y+22))
    c.save(path)
errs=[]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=br.new_context(viewport={"width":390,"height":844},device_scale_factor=1);ctx.add_init_script(SHIM)
    pg=ctx.new_page();pg.on("pageerror",lambda e:errs.append(str(e)))
    pg.goto("file:///tmp/bt/t.html");pg.evaluate("localStorage.setItem('pokedive.v1',%s)"%json.dumps(json.dumps(S)));pg.wait_for_timeout(1500);pg.reload();pg.wait_for_timeout(3000)
    print('v2',pg.evaluate("document.documentElement.getAttribute('data-v2')"),'ver',pg.evaluate("__T.store().ver"))
    def shot(clip=None):return Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')
    pg.click('#btn-raid');pg.wait_for_timeout(1500)
    full=[('Raid screen',shot())]
    pg.evaluate("document.getElementById('s-raid').scrollTop=260");pg.wait_for_timeout(400);full.append(('Scrolled down',shot()));pg.evaluate("document.getElementById('s-raid').scrollTop=0");pg.wait_for_timeout(300)
    ms=pg.evaluate("(function(){var n=0,t0=performance.now();return new Promise(function(res){(function f(){n++;if(performance.now()-t0<2000)requestAnimationFrame(f);else res(Math.round(n/2));})();});})()");print('fps on raid',ms)
    name=pg.evaluate("__T.raidAnswer().name")
    clip={'x':0,'y':0,'width':390,'height':400}
    pg.fill('#raid-input',name);pg.press('#raid-input','Enter')
    T=[1500,3450,3900,4500,5000,5350,5700,6100,6500,7300,9650,9800,10000,10500];t0=0;tiles=[]
    for t in T:
        pg.wait_for_timeout(t-t0);t0=t;tiles.append(('%.1fs'%(t/1000),shot(clip)))
    sheet(tiles,TAG+'_catch.png',7)
    pg.wait_for_timeout(900);full.append(('After the catch',shot()))
    r=pg.evaluate("JSON.stringify({done:__T.store().raid.done,won:__T.store().raid.won})");print('raid',r)
    pg.evaluate("document.querySelector('#s-raid [data-home]').click()");pg.wait_for_timeout(900);full.append(('Back home',shot()))
    sheet(full,TAG+'_full.png',4)
    pg.click('#btn-groups');pg.wait_for_timeout(1200);g=[('intro 1.2s',shot())];pg.wait_for_timeout(2300)
    pz=pg.evaluate("__T.pz()")
    for gi in (0,1,2,3):
        for id in pz[gi][2]:pg.click('.gtile[data-id="%d"]'%id)
        pg.wait_for_timeout(200);pg.click('#g-submit');pg.wait_for_timeout(1000);g.append(('group %d'%(gi+1),shot()));pg.wait_for_timeout(1800)
    pg.wait_for_timeout(2500);g.append(('done',shot()))
    print('groups',pg.evaluate("JSON.stringify({done:__T.store().groups.done,won:__T.store().groups.won,m:__T.store().groups.mistakes})"),'left in overlay',pg.evaluate("document.getElementById('g-throw').children.length"))
    sheet(g,TAG+'_grp.png',6)
    # reopen both: no replay, no errors
    pg.evaluate("document.querySelector('#s-groups [data-home]').click()");pg.wait_for_timeout(500);pg.click('#btn-raid');pg.wait_for_timeout(800);pg.evaluate("document.querySelector('#s-raid [data-home]').click()");pg.wait_for_timeout(400)
    pg.click('#btn-daily');pg.wait_for_timeout(1500);print('screens',pg.evaluate("[].slice.call(document.querySelectorAll('.screen')).filter(function(s){return !s.hidden}).map(function(s){return s.id})"))
    br.close()
print('errs',errs[:4])
