from playwright.sync_api import sync_playwright
import json,sys
sys.path.insert(0,'/home/claude/pokedive/work/q')
from merge import mine,M,names
B='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/'
ids=json.load(open(sys.argv[1]));out=sys.argv[2]
ab=lambda l:''.join(x[:3]+' ' for x in l) if l else '?'
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=br.new_page(viewport={"width":1560,"height":900})
    html="<body style='margin:4px;background:#c8ccd4;font:10px sans-serif'><div style='display:flex;flex-wrap:wrap'>"+"".join("<div style='width:86px;height:104px;text-align:center;overflow:hidden'><img src='%s%d.png' width=72 height=72 style='image-rendering:pixelated;display:block;margin:0 auto -6px'><b>%d %s</b><br>me: %s<br>px: %s</div>"%(B,i,i,names[i-1][:8],ab(mine[i]),ab(M[str(i)])) for i in ids)+"</div></body>"
    pg.set_content(html);pg.wait_for_timeout(4000);pg.screenshot(path=out,full_page=True);br.close()
