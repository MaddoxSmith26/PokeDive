from playwright.sync_api import sync_playwright
import sys
B="https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/"
F=sys.argv[1:]
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=br.new_page();pg.goto("file:///tmp/bt/q.html");pg.wait_for_timeout(800)
    for f in F:
        try:
            t=pg.evaluate("(u)=>fetch(u).then(r=>r.ok?r.text():'ERR '+r.status)",B+f)
        except Exception as e:t='EXC '+str(e)[:80]
        if t.startswith('ERR') or t.startswith('EXC'):print(f,t);continue
        open('/tmp/pk/'+f,'w').write(t);print(f,len(t),t.count('\n'))
    br.close()
