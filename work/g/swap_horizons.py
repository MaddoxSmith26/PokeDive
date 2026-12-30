"""Replace the Horizons group (Liko, Roy, Dot) in bank 3 with another group, keeping every rule."""
import json,random,datetime
from gen import *
P='/home/claude/pokedive/index.html';s=open(P).read()
a=s.index('GROUPS_BANK3=')+13;b=s.index('];\n',a)+1;bank=json.loads(s[a:b])
bad="Liko, Roy or Dot's Pokémon in Pokémon Horizons";rd=random.Random(7)
use={}
for d,p in enumerate(bank):
    for g in p:use.setdefault(g[1],[]).append(d)
for d,p in enumerate(bank):
    for k,g in enumerate(p):
        if g[1]!=bad:continue
        day=datetime.date(2026,12,27)+datetime.timedelta(d);print('puzzle',d,day)
        assert d>2
        others=[h for h in p if h is not g];fam={BY[h[1]]['f'] for h in others};taken={i for h in others for i in h[2]}
        opts=[c for c in CAT if c['d']==3 and c['n']!=bad and c['f'] not in fam and all(min(abs(d-x),N-abs(d-x))>=GAP for x in use.get(c['n'],[])) and not (c['all']&taken)]
        opts.sort(key=lambda c:(len(use.get(c['n'],[])),rd.random()))
        near={i for q in range(max(0,d-5),min(N,d+6)) if q!=d for h in bank[q] for i in h[2]}
        for c in opts:
            pool=[i for i in c['core'] if i not in near and not any(i in BY[h[1]]['all'] for h in others)];pool.sort(key=lambda i:-FAME[i]);pick=[];rt=set()
            for i in pool[:12]:
                if root(i) in rt:continue
                pick.append(i);rt.add(root(i))
            if len(pick)>=4:
                pick=rd.sample(pick,4);p[k]=['U',c['n'],pick];use.setdefault(c['n'],[]).append(d);print('  now',c['n'],[DEX[i-1] for i in pick]);break
        else:raise SystemExit('no option')
for p in bank:
    ids=[i for g in p for i in g[2]];assert len(set(ids))==16
    for g in p:
        for h in p:
            for i in g[2]:assert (i in BY[h[1]]['core'])==(g is h) and (g is h or i not in BY[h[1]]['all'])
s=s[:a]+json.dumps(bank,ensure_ascii=False,separators=(',',':'))+s[b:]
x="v6hor:['L','anime2']";assert s.count(x)==1;s=s.replace(x,"v6hor:['','']")
open(P,'w').write(s);print('left in groups:',sum(g[1]==bad for p in bank for g in p))
