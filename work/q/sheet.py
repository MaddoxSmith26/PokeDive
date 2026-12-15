from playwright.sync_api import sync_playwright
import json,sys
A=json.load(open('/tmp/pk/acc.json'))
names=open('/home/claude/pokedive/index.html').read().split('var DEX="')[1].split('"')[0].split('|')
B='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/'
cols=sys.argv[1:]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=br.new_page(viewport={"width":1560,"height":900})
    for c in cols:
        ids=[i for i in range(1,1026) if c in A[str(i)]]
        html="<body style='margin:4px;background:#c8ccd4;font:9px sans-serif'><b style='font-size:16px'>%s (%d)</b><div style='display:flex;flex-wrap:wrap'>"%(c.upper(),len(ids))+"".join("<div style='width:52px;height:60px;text-align:center;overflow:hidden;%s'><img src='%s%d.png' width=48 height=48 style='image-rendering:pixelated;display:block;margin:0 auto -4px'>%s</div>"%('background:#e8ecf0' if A[str(i)][0]==c else '',B,i,names[i-1][:9]) for i in ids)+"</div></body>"
        pg.set_content(html);pg.wait_for_timeout(3500);pg.screenshot(path='/tmp/pk/s_%s.png'%c,full_page=True)
    br.close()
