import json
from cats import *
P=[]
def put(id,s,g,c,q,ids):P.append([id,s,g,c,q,sorted(ids)])
H={c['n']:c for c in C}
for c in C:
    if not c.get('ok') or not c['q']:continue
    ids=c['ok']
    if c['n']=='On the box of a main series game':continue  # the dive already has this one
    g={'look':'body','anime':'anime','games':'games','x':'anime','based':'inspire','theme':'body'}[c['f']]
    N_=len(ids)>=20
    put('v6'+str(len(P)),'N' if N_ else 'L',('anime' if g=='games' else g) if N_ else g+'2',{'body':'look','games':'games','anime':'anime','inspire':'inspire'}[g],'Name a Pokémon '+c['q'],ids)
def allof(n):
    k=H[n];return k['core']|k['block']
for r in 'Kanto Johto Hoenn Sinnoh Unova Kalos Alola'.split():
    pass
import re
src=open('cats.py').read()
def two(n):
    m=re.search(r"hand\('"+re.escape(n.replace("'","\\'"))+r"',\d,'\w+','((?:[^'\\]|\\.)*)'",src);t=m[1].replace("\\'","'");a=(t+'||').split('|');return L(a[0])|L(a[1])
for r in 'Kanto Johto Hoenn Sinnoh Unova Kalos Alola'.split():
    put('v6a'+r,'L','anime2','anime','Name a Pokémon that Ash caught or raised on his %s journey in the anime'%(r if r!='Kanto' else 'Kanto or Orange Islands'),two("Ash's %s Pokémon in the anime"%r))
put('v6ash8','L','anime2','anime','Name a Pokémon from Ash\'s World Championship team in the anime (earlier stages he had count)',two("On Ash's World Championship team"))
put('v6serena','L','anime2','anime','Name a Pokémon that Iris or Serena has had in the anime',two("Iris's or Serena's Pokémon in the anime"))
put('v6clem','L','anime2','anime','Name a Pokémon that Clemont or Cilan has had in the anime',two("Clemont's or Cilan's Pokémon in the anime"))
put('v6hor','N','anime','anime','Name a Pokémon that Liko, Roy or Dot has had in Pokémon Horizons',two("Liko, Roy or Dot's Pokémon in Pokémon Horizons"))
put('v6red','L','games2','games','Name a Pokémon from Red\'s team atop Mt. Silver',two("On Red's team atop Mt. Silver"))
put('v6cyn','L','games2','games','Name a Pokémon from Champion Cynthia\'s team in the Sinnoh games',two("On Champion Cynthia's team in the Sinnoh games"))
put('v6leon','L','games2','games','Name a Pokémon from Leon\'s Champion team in Sword and Shield (starters he can have count)',two("On Leon's team in Sword and Shield"))
put('v6kgl','L','games2','games','Name the highest-level Pokémon of a Kanto Gym Leader in Red and Blue',two("Kanto Gym Leaders' aces in Red and Blue"))
put('v6jgl','L','games2','games','Name the highest-level Pokémon of a Johto Gym Leader in Gold and Silver',two("Johto Gym Leaders' aces in Gold and Silver"))
put('v6bird','N','body','region','Name a Pokémon from the line of an early-route bird (like Pidgey or Starly)',L('Pidgey+,Hoothoot+,Taillow+,Starly+,Pidove+,Fletchling+,Pikipek+,Rookidee+,Wattrel+,Spearow+,Wingull+'))
put('v6bug','N','body','region','Name a Pokémon from the line of an early-route Bug type (like Caterpie or Wurmple)',L('Caterpie+,Weedle+,Wurmple+,Sewaddle+,Scatterbug+,Grubbin+,Blipbug+,Tarountula+,Ledyba+,Spinarak+,Kricketot+,Venipede+,Nymble+,Burmy+,Combee+'))
put('v6crit','N','body','region','Name a Pokémon from the line of an early-route Normal-type critter (like Rattata or Bidoof)',L('Rattata+,Sentret+,Zigzagoon+,Bidoof+,Patrat+,Bunnelby+,Yungoos+,Skwovet+,Lechonk+,Lillipup+,Wooloo+,Tandemaus+'))
for g in ('Mouse','Dragon','Fox','Poison Pin','Mushroom'):
    s=[i for i in ALL if genus[i]==g+' Pokémon'];put('v6g'+g.replace(' ',''),'L','genus','dex','Name a Pokémon that the Pokédex calls the "%s Pokémon"'%g,s)
bank=json.load(open('bank3.json'))
js="/* Professor's Groups from Dec 27, 2026: 120 puzzles from about 230 kinds of group (built by work/g/gen.py).\n   No kind of group comes back for at least 26 days, and every Pokémon fits exactly one group. */\nvar GROUPS3_FROM='2026-12-27',GROUPS_BANK3="+json.dumps(bank,ensure_ascii=False,separators=(',',':'))+";\n"
open('bank3.js','w').write(js)
q="var Q6D="+json.dumps(P,ensure_ascii=False,separators=(',',':'))+";\n"
open('q6d.js','w').write(q);print(len(js),len(q),len(P))
for p in P:print(p[0],p[1],p[2],p[4],len(p[5]))
