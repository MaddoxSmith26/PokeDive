import csv,json,re,collections,sys
PK='/tmp/pk/'
R=lambda f:list(csv.DictReader(open(PK+f)))
html=open('/home/claude/pokedive/index.html').read()
DEX=html.split('var DEX="')[1].split('"')[0].split('|')
def norm(s):
    import unicodedata
    s=unicodedata.normalize('NFD',s.lower());return re.sub(r'[^a-z0-9]','',''.join(c for c in s if unicodedata.category(c)!='Mn').replace('♀','f').replace('♂','m'))
NID={norm(n):i+1 for i,n in enumerate(DEX)}
sp=R('pokemon_species.csv');frm={int(r['id']):int(r['evolves_from_species_id'] or 0) for r in sp}
def root(i):
    while frm[i]:i=frm[i]
    return i
fam=collections.defaultdict(list)
for i in range(1,1026):fam[root(i)].append(i)
def ids(txt):
    out=[]
    for tok in re.split(r'\s*,\s*',txt.strip()):
        if not tok:continue
        plus=tok.endswith('+');n=norm(tok.rstrip('+'))
        if n not in NID:sys.exit('unknown name '+tok)
        i=NID[n]
        for x in (fam[root(i)] if plus else [i]):
            if x not in out:out.append(x)
    return sorted(out)
INSP={
'cat':"Meowth+, Skitty+, Shinx+, Glameow+, Purrloin+, Litleo+, Espurr+, Litten+, Sprigatito+, Zeraora, Raikou, Mew, Espeon, Solgaleo, Chien-Pao",
'dog':"Growlithe+, Snubbull+, Houndour+, Poochyena+, Electrike+, Riolu+, Lillipup+, Furfrou, Rockruff+, Yamper+, Fidough+, Maschiff+, Greavard+, Smeargle, Zacian, Zamazenta, Okidogi, Suicune, Entei",
'fox':"Vulpix+, Zorua+, Fennekin+, Nickit+, Eevee",
'bear':"Teddiursa+, Spinda, Cubchoo+, Pancham+, Stufful+, Kubfu+, Munchlax+",
'monkey':"Mankey+, Aipom+, Chimchar+, Pansage+, Pansear+, Panpour+, Oranguru, Passimian, Grookey+, Darumaka+, Zarude, Munkidori, Vigoroth, Slaking",
'rodent':"Rattata+, Pichu+, Sandshrew+, Bidoof+, Pachirisu, Emolga, Dedenne, Skwovet+, Morpeko, Pawmi+, Tandemaus+, Minccino+, Patrat+, Marill+, Cyndaquil+, Plusle, Minun, Togedemaru",
'rabbit':"Buneary+, Bunnelby+, Scorbunny+, Azumarill, Marill, Azurill, Plusle, Minun",
'horse':"Ponyta+, Blitzle+, Keldeo, Mudbray+, Glastrier, Spectrier, Arceus",
'pig':"Swinub+, Spoink+, Tepig+, Lechonk+",
'sheep':"Mareep+, Skiddo+, Wooloo+, Tauros, Miltank, Bouffalant, Cobalion, Terrakion, Tapu Bulu, Whimsicott",
'frog':"Poliwag+, Croagunk+, Tympole+, Froakie+, Bulbasaur+, Tadbulb+",
'turtle':"Squirtle+, Torkoal, Turtwig+, Tirtouga+, Turtonator, Chewtle+, Shuckle, Terapagos",
'snake':"Ekans+, Seviper, Snivy+, Silicobra+, Dunsparce+, Onix+, Dratini, Dragonair, Zygarde",
'fish':"Horsea+, Goldeen+, Magikarp, Chinchou+, Qwilfish+, Remoraid, Mantine+, Carvanha+, Barboach+, Feebas, Relicanth, Luvdisc, Huntail, Gorebyss, Finneon+, Basculin+, Alomomola, Tynamo+, Stunfisk, Skrelp+, Wishiwashi, Bruxish, Arrokuda+, Dracovish, Arctovish, Wiglett+, Veluza, Dondozo, Tatsugiri",
'bird':"Pidgey+, Spearow+, Farfetch'd+, Doduo+, Articuno, Zapdos, Moltres, Hoothoot+, Natu+, Murkrow+, Delibird, Skarmory, Lugia, Ho-Oh, Torchic+, Taillow+, Wingull+, Swablu+, Starly+, Piplup+, Chatot, Pidove+, Ducklett+, Rufflet+, Vullaby+, Archen+, Fletchling+, Hawlucha, Rowlet+, Pikipek+, Oricorio, Rookidee+, Cramorant, Eiscue, Quaxly+, Squawkabilly, Wattrel+, Bombirdier, Flamigo, Flittle+, Psyduck+, Yveltal, Tapu Koko, Iron Bundle",
'food':"Exeggcute+, Cherubi+, Vanillite+, Swirlix+, Pumpkaboo+, Bounsweet+, Applin+, Sinistea+, Milcery+, Poltchageist+, Smoliv+, Capsakid+, Fidough+, Tatsugiri, Nacli+, Tropius, Pecharunt, Seedot+, Sunkern",
'object':"Magnemite+, Voltorb+, Chimecho+, Baltoy+, Shuppet+, Bronzor+, Rotom, Yamask+, Trubbish+, Klink+, Litwick+, Golett+, Honedge+, Klefki, Sandygast+, Dhelmise, Stakataka, Rolycoly+, Stonjourner, Duraludon+, Varoom+, Gimmighoul+, Porygon+, Unown, Beldum+, Sinistea+, Poltchageist+, Regirock, Regice, Registeel, Magearna, Spiritomb, Drifloon+, Mimikyu, Nosepass+, Meltan+",
'dino':"Omanyte+, Kabuto+, Aerodactyl, Lileep+, Anorith+, Cranidos+, Shieldon+, Tirtouga+, Archen+, Tyrunt+, Amaura+, Dracozolt, Arctozolt, Dracovish, Arctovish, Chikorita+, Tropius, Larvitar+, Axew+, Lapras, Relicanth, Frigibax+, Groudon, Mamoswine, Yanmega, Genesect, Great Tusk, Scream Tail, Brute Bonnet, Flutter Mane, Slither Wing, Sandy Shocks, Roaring Moon, Koraidon, Walking Wake, Gouging Fire, Raging Bolt",
'plant':"Bulbasaur+, Oddish+, Bellsprout+, Exeggutor, Tangela+, Chikorita+, Hoppip+, Sunkern+, Sudowoodo+, Seedot+, Lotad+, Shroomish+, Roselia+, Cacnea+, Tropius, Cherubi+, Carnivine, Snover+, Petilil+, Cottonee+, Maractus, Foongus+, Ferroseed+, Paras+, Phantump+, Pumpkaboo+, Flabébé+, Morelull+, Bounsweet+, Comfey, Dhelmise, Gossifleur+, Applin+, Smoliv+, Bramblin+, Toedscool+, Capsakid+, Wo-Chien, Shaymin, Leafeon, Torterra",
'sea':"Krabby+, Shellder+, Staryu+, Tentacool+, Seel+, Omanyte+, Kabuto+, Corsola+, Octillery, Wailmer+, Corphish+, Clamperl, Spheal+, Kyogre, Shellos+, Phione, Manaphy, Frillish+, Binacle+, Inkay+, Clauncher+, Popplio+, Wimpod+, Pyukumuku, Mareanie+, Crabrawler+, Clobbopus+, Pincurchin, Finizen+, Cetoddle+, Klawf, Dwebble+, Nihilego",
'deer':"Stantler+, Deerling+, Xerneas, Virizion, Cobalion",
'bat':"Zubat+, Gligar+, Woobat+, Noibat+, Lunala",
'spider':"Spinarak+, Joltik+, Dewpider+, Tarountula+, Skorupi+, Gligar+",
'moth':"Caterpie+, Venonat+, Wurmple+, Burmy+, Larvesta+, Scatterbug+, Snom+, Slither Wing, Iron Moth, Masquerain",
'beetle':"Pinsir, Heracross, Karrablast+, Grubbin+, Blipbug+, Ledyba+, Rellor+, Volbeat, Illumise, Genesect",
'crab':"Krabby+, Corphish+, Dwebble+, Clauncher+, Crabrawler+, Klawf, Kabuto+",
'squid':"Tentacool+, Octillery, Omanyte+, Inkay+, Frillish+, Clobbopus+, Nihilego",
'whale':"Seel+, Wailmer+, Spheal+, Kyogre, Popplio+, Finizen+, Cetoddle+",
'lizard':"Charmander+, Treecko+, Kecleon, Helioptile+, Salandit+, Sobble+, Scraggy+, Cyclizar, Wooper+, Mudkip+, Slowpoke+, Koraidon, Miraidon",
'croc':"Totodile+, Sandile+, Fuecoco+",
'elephant':"Phanpy+, Rhyhorn+, Hippopotas+, Cufant+, Mamoswine, Great Tusk, Iron Treads",
'weapon':"Honedge+, Kartana, Pawniard+, Tinkatink+, Ceruledge, Armarouge, Gallade, Escavalier, Timburr+, Dhelmise, Klefki, Zacian, Zamazenta, Chien-Pao, Kleavor, Dragapult, Clawitzer, Blastoise, Remoraid, Magmortar, Genesect, Iron Valiant",
'toy':"Shuppet+, Baltoy+, Mimikyu, Stufful+, Drifloon+, Hitmontop, Castform, Darumaka+",
'mushroom':"Paras+, Shroomish+, Foongus+, Morelull+, Toedscool+, Brute Bonnet",
'flower':"Gloom, Vileplume, Bellossom, Sunkern+, Roselia+, Cherubi+, Petilil+, Flabébé+, Comfey, Fomantis+, Gossifleur+, Shaymin, Ivysaur, Venusaur, Meganium, Maractus, Hoppip+",
'tree':"Sudowoodo+, Exeggutor, Seedot+, Grotle, Torterra, Snover+, Phantump+, Tropius, Dolliv, Arboliva",
'space':"Clefairy+, Staryu+, Lunatone, Solrock, Jirachi, Deoxys, Cresselia, Darkrai, Elgyem+, Minior, Cosmog+, Necrozma, Celesteela, Volcarona, Sunkern+, Umbreon, Espeon, Eternatus, Palkia",
'gem':"Geodude+, Onix+, Roggenrola+, Carbink, Diancie, Sableye, Rolycoly+, Nacli+, Glimmet+, Stonjourner, Minior, Lunatone, Solrock, Regirock, Terapagos",
'machine':"Magnemite+, Porygon+, Beldum+, Klink+, Golett+, Genesect, Magearna, Varoom+, Cyclizar, Koraidon, Miraidon, Rotom, Celesteela, Dragapult, Carkol, Orbeetle, Iron Treads, Iron Bundle, Iron Hands, Iron Jugulis, Iron Moth, Iron Thorns, Iron Valiant, Iron Leaves, Iron Boulder, Iron Crown",
}
INS={k:ids(v) for k,v in INSP.items()}
WING=ids("Charizard, Dragonite, Salamence, Hydreigon, Reshiram, Zekrom, Kyurem, Druddigon, Flygon, Vibrava, Tropius, Gligar, Gliscor, Togetic, Togekiss, Clefairy, Clefable, Dunsparce, Dudunsparce, Giratina, Latias, Latios, Lugia, Ho-Oh, Celebi, Hawlucha, Lunala, Naganadel, Roaring Moon, Iron Jugulis, Iron Moth, Slither Wing, Sirfetch'd, Farfetch'd, Delibird, Decidueye, Dartrix, Rowlet, Oricorio, Flapple, Volcarona, Scizor, Scyther, Kleavor, Aerodactyl, Zubat+, Yveltal, Noibat+, Corviknight, Frosmoth, Articuno, Zapdos, Moltres, Skarmory, Archeops, Archen, Sigilyph, Mandibuzz, Braviary, Yanmega, Yanma, Butterfree, Beedrill, Venomoth, Ledyba+, Beautifly, Dustox, Masquerain, Ninjask, Mothim, Vespiquen, Combee, Vivillon, Cutiefly+, Woobat+, Honchkrow, Murkrow, Altaria, Swablu, Pelipper, Wingull, Xatu, Natu, Talonflame, Fletchinder, Fletchling, Toucannon, Trumbeak, Pikipek, Kilowattrel, Wattrel, Bombirdier, Flamigo, Squawkabilly, Cramorant, Rookidee+, Staraptor, Staravia, Starly, Swellow, Taillow, Unfezant, Tranquill, Pidove, Swanna, Ducklett, Rufflet, Vullaby, Chatot, Noctowl, Hoothoot, Pidgey+, Spearow+, Volbeat, Illumise, Shedinja, Tapu Koko, Buzzwole")
SNAKE=ids("Ekans, Arbok, Onix, Gyarados, Dratini, Dragonair, Dunsparce, Steelix, Seviper, Milotic, Huntail, Gorebyss, Rayquaza, Serperior, Zygarde, Silicobra, Sandaconda, Orthworm, Dudunsparce, Eelektrik, Tynamo, Wiglett, Wugtrio")
TWO7=ids("Doduo, Dodrio, Torchic, Exeggutor, Dracovish, Flittle, Shroomish, Seedot, Bonsly, Wooper, Poliwag, Oddish, Tangela, Cherrim, Roggenrola, Bounsweet, Hatenna, Smoliv, Toedscool, Stonjourner, Carkol")
NOLIMB=ids("Metapod, Kakuna, Pupitar, Slugma, Goomy, Snom, Applin, Pyukumuku, Shellos")
# ---- alternate forms
pk=R('pokemon.csv');types=collections.defaultdict(list)
for r in R('pokemon_types.csv'):types[int(r['pokemon_id'])].append(int(r['type_id'])-1)
stats=collections.defaultdict(lambda:[0]*6)
for r in R('pokemon_stats.csv'):stats[int(r['pokemon_id'])][int(r['stat_id'])-1]=int(r['base_stat'])
abil=collections.defaultdict(list)
for r in R('pokemon_abilities.csv'):abil[int(r['pokemon_id'])].append(int(r['ability_id']))
fmeta={int(r['pokemon_id']):r for r in R('pokemon_forms.csv') if r['is_default']=='1'}
ALT=[];skip=('totem','gmax','-cap','starter','cosplay','rock-star','belle','pop-star','phd','libre','-alola','-galar','-hisui','-paldea','own-tempo','battle-bond','-dada','original','busted','-construct','power-construct','eternamax','family-of','three-segment','-roaming','gulping','gorging','-low-key')
for r in pk:
    i=int(r['id'])
    if i<10000:continue
    idn=r['identifier'];s=int(r['species_id'])
    if s>1025 or any(x in idn for x in skip):continue
    base=byid=None
    bn=DEX[s-1];bslug=[x['identifier'] for x in pk if int(x['id'])==s][0]
    # the default variety's identifier can carry a form suffix; find the form words by removing the species slug
    spslug=[x['identifier'] for x in sp if int(x['id'])==s][0]
    suf=idn[len(spslug):].strip('-')
    mega='mega' in suf.split('-');primal=suf=='primal'
    same=sorted(types[i])==sorted(types[s]) and stats[i]==stats[s]
    if same and not mega:continue
    w=[x.capitalize() for x in suf.split('-') if x not in('mega','primal')]
    if mega:name='Mega '+bn+((' '+' '.join(w)) if w else '');kind='m'
    elif primal:name='Primal '+bn;kind='p'
    else:name=bn+' ('+' '.join(w)+')';kind='f'
    al=set();b=norm(bn);fw=norm(''.join(w))
    if mega:al|={'mega'+b+fw,b+'mega'+fw,'mega'+fw+b}
    elif primal:al|={'primal'+b,b+'primal'}
    else:al|={b+fw,fw+b}
    al.add(norm(name))
    ALT.append([name,s,''.join(chr(97+t) for t in types[i]),stats[i],abil[i],int(r['height']),int(r['weight']),kind,sorted(al)])
# ---- evolution methods: letters per species. S item/stone, T trade, F friendship, D time of day, H held item, M knows a move, O other special, L level only
ev=R('pokemon_evolution.csv');trg={r['id']:r['identifier'] for r in R('evolution_triggers.csv')}
TO=collections.defaultdict(set);FROM=collections.defaultdict(set)
TRADED={int(r['evolved_species_id']) for r in ev if trg[r['evolution_trigger_id']]=='trade'}
for r in ev:
    e=int(r['evolved_species_id'])
    if e>1025:continue
    if trg[r['evolution_trigger_id']]=='use-item' and e in TRADED:continue
    t=trg[r['evolution_trigger_id']];c=set()
    g=lambda k:r.get(k) not in('','0',None)
    if t=='use-item':c.add('S')
    if t=='trade':c.add('T')
    if g('minimum_happiness') or g('minimum_affection'):c.add('F')
    if g('time_of_day'):c.add('D')
    if g('held_item_id'):c.add('H')
    if g('known_move_id') or g('known_move_type_id'):c.add('M')
    if t not in('level-up','use-item','trade') or g('location_id') or g('party_species_id') or g('party_type_id') or g('relative_physical_stats') or g('needs_overworld_rain') or g('turn_upside_down') or g('minimum_beauty') or g('trade_species_id'):c.add('O')
    if not c:c.add('L')
    FROM[e]|=c;TO[frm[e]]|=c
EVO=[''.join(sorted(TO[i]))+'|'+''.join(sorted(FROM[i])) for i in range(1,1026)]
# tidy: collapse look-alike duplicates, friendlier names and extra spellings
drop=lambda n:n.startswith(('Pumpkaboo','Gourgeist')) or n in('Mega Meowstic Female','Mega Tatsugiri Droopy','Mega Tatsugiri Stretchy') or (n.startswith('Minior') and n!='Minior (Red)')
ALT=[a for a in ALT if not drop(a[0])]
REN={'Mega Meowstic Male':'Mega Meowstic','Mega Tatsugiri Curly':'Mega Tatsugiri','Minior (Red)':'Minior (Core)','Zygarde (10)':'Zygarde (10%)'}
EXTRA={'Zygarde (10%)':['zygarde10','10zygarde','zygarde10percent','tenpercentzygarde'],'Zygarde (Complete)':['zygarde100','100zygarde','perfectzygarde'],'Minior (Core)':['miniorcore','coreminior'],
'Necrozma (Dusk)':['duskmanenecrozma','necrozmaduskmane'],'Necrozma (Dawn)':['dawnwingsnecrozma','necrozmadawnwings'],'Calyrex (Ice)':['iceridercalyrex','calyrexicerider'],'Calyrex (Shadow)':['shadowridercalyrex','calyrexshadowrider'],
'Ogerpon (Wellspring Mask)':['wellspringogerpon','ogerponwellspring'],'Ogerpon (Hearthflame Mask)':['hearthflameogerpon','ogerponhearthflame'],'Ogerpon (Cornerstone Mask)':['cornerstoneogerpon','ogerponcornerstone'],
'Oricorio (Pau)':['oricoriopau','pauoricorio'],'Greninja (Ash)':['ashgreninja'],'Mega Meowstic':['megameowstic','meowsticmega'],'Mega Tatsugiri':['megatatsugiri','tatsugirimega'],
'Urshifu (Rapid Strike)':['rapidstrikeurshifu','urshifurapidstrike'],'Indeedee (Female)':['indeedeef','femaleindeedee'],'Terapagos (Terastal)':['terastalterapagos'],'Terapagos (Stellar)':['stellarterapagos']}
for a in ALT:
    a[0]=REN.get(a[0],a[0]);al=set(a[8]);al.add(norm(a[0]))
    if a[7]=='m':
        b=norm(DEX[a[1]-1]);w=norm(a[0]).replace('mega','').replace(b,'')
        if w:al|={b+w,'mega'+w+b}
    al|=set(EXTRA.get(a[0],[]));a[8]=sorted(al)
out={'look':open('/home/claude/pokedive/work/q/color_final.txt').read(),'ins':INS,'wing':WING,'snake':SNAKE,'two7':TWO7,'nolimb':NOLIMB,'alt':ALT,'evo':'.'.join(EVO)}
js='var Q5D='+json.dumps(out,separators=(',',':'),ensure_ascii=False)+';'
open('/home/claude/pokedive/work/q/q5d.js','w').write(js)
print('bytes',len(js),'alt',len(ALT),collections.Counter(a[7] for a in ALT))
print([a[0] for a in ALT if a[7]=='f'])
print({k:len(v) for k,v in INS.items()})
c=collections.Counter(ch for e in EVO for ch in e.split('|')[0]);print('evolves by',c)
