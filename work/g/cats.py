"""Category pool for Professor's Groups (bank 3) and the v6 Daily Dive prompts.
Hand lists are (core | also | block): core can be used in a puzzle, also is true but less obvious,
block is arguable. A puzzle never puts any of the three outside its own group."""
import csv,json,re,collections,sys,unicodedata
PK='/tmp/pk/';R=lambda f:list(csv.DictReader(open(PK+f)))
html=open('/home/claude/pokedive/index.html').read()
DEX=html.split('var DEX="')[1].split('"')[0].split('|')
def norm(s):
    s=s.replace('♀','f').replace('♂','m');s=unicodedata.normalize('NFD',s.lower());return re.sub(r'[^a-z0-9]','',s)
NID={norm(n):i+1 for i,n in enumerate(DEX)}
ALL=range(1,1026)
sp={int(r['id']):r for r in R('pokemon_species.csv')};frm={i:int(sp[i]['evolves_from_species_id'] or 0) for i in sp}
kids=collections.defaultdict(list)
for i in ALL:
    if frm[i]:kids[frm[i]].append(i)
def root(i):
    while frm[i]:i=frm[i]
    return i
fam=collections.defaultdict(list)
for i in ALL:fam[root(i)].append(i)
def L(t):
    o=set()
    for k in t.split(','):
        k=k.strip()
        if not k:continue
        p=k.endswith('+');n=norm(k.rstrip('+'))
        if n not in NID:sys.exit('unknown '+k)
        o|=set(fam[root(NID[n])]) if p else {NID[n]}
    return o
F=json.load(open(PK+'fame.json'));FAME=F['fame'];SHAPE=F['shape']
types=collections.defaultdict(list)
for r in R('pokemon_types.csv'):
    if int(r['pokemon_id'])<=1025:types[int(r['pokemon_id'])].append(int(r['type_id'])-1)
TN='Normal Fighting Flying Poison Ground Rock Bug Ghost Steel Fire Water Grass Electric Psychic Ice Dragon Dark Fairy'.split()
st=collections.defaultdict(lambda:[0]*6)
for r in R('pokemon_stats.csv'):
    if int(r['pokemon_id'])<=1025 and int(r['stat_id'])<=6:st[int(r['pokemon_id'])][int(r['stat_id'])-1]=int(r['base_stat'])
abn={int(r['id']):r['identifier'] for r in R('abilities.csv')};ab=collections.defaultdict(set)
for r in R('pokemon_abilities.csv'):
    if int(r['pokemon_id'])<=1025:ab[int(r['pokemon_id'])].add(abn[int(r['ability_id'])])
pk={int(r['id']):r for r in R('pokemon.csv')};ht={i:int(pk[i]['height']) for i in ALL};wt={i:int(pk[i]['weight']) for i in ALL}
egg=collections.defaultdict(set)
for r in R('pokemon_egg_groups.csv'):egg[int(r['species_id'])].add(int(r['egg_group_id']))
genus={int(r['pokemon_species_id']):r['genus'] for r in R('pokemon_species_names.csv') if r['local_language_id']=='9'}
trg={r['id']:r['identifier'] for r in R('evolution_triggers.csv')};items={r['id']:r['identifier'] for r in R('items.csv')};ev=R('pokemon_evolution.csv')
LEG={i for i in ALL if sp[i]['is_legendary']=='1' or sp[i]['is_mythical']=='1'};MYTH={i for i in ALL if sp[i]['is_mythical']=='1'}
varid=collections.defaultdict(list)
for i,r in pk.items():varid[int(r['species_id'])].append(r['identifier'])
def forms(w):return {i for i in ALL if any(w in x.split('-') for x in varid[i][1:])}
REG=[(1,151,'Kanto'),(152,251,'Johto'),(252,386,'Hoenn'),(387,493,'Sinnoh'),(494,649,'Unova'),(650,721,'Kalos'),(722,809,'Alola'),(810,898,'Galar'),(906,1025,'Paldea')]
Q5D=json.loads(open('/home/claude/pokedive/work/q/q5d.js').read()[8:-1]);INS={k:set(v) for k,v in Q5D['ins'].items()}
LOOK=Q5D['look'].strip().split('.');OFFC={1:'black',2:'blue',3:'brown',4:'gray',5:'green',6:'pink',7:'purple',8:'red',9:'white',10:'yellow'}
C=[]  # name, difficulty 1-4, family, core, blocked
def add(n,d,f,core,block=(),q=None):
    core=set(core);C.append(dict(n=n,d=d,f=f,core=core,block=set(block)-core,q=q))
def hand(n,d,f,txt,q=None,dive=True):
    p=[L(x) for x in (txt+'||').split('|')[:3]]
    C.append(dict(n=n,d=d,f=f,core=p[0],block=(p[1]|p[2])-p[0],q=q,ok=(p[0]|p[1]) if q and dive else None))
# ---------- easy
for t,n in enumerate(TN):add(n+' types',1,'type',[i for i in ALL if t in types[i]])
add('Eeveelutions',1,'starter',L('Eevee+')-L('Eevee'),L('Eevee'))
add('Baby Pokémon',1,'evo',[i for i in ALL if sp[i]['is_baby']=='1'])
for k,(a,n) in enumerate([(0,'Grass'),(3,'Fire'),(6,'Water')]):
    S=set()
    for b in (1,152,252,387,495,650,722,810,906):S|=set(fam[b+a])
    add(n+'-type starters (any stage)',1,'starter',S)
ST=set().union(*[set(fam[b+a]) for b in (1,152,252,387,495,650,722,810,906) for a in (0,3,6)])
add('Final-stage starters',1,'starter',[i for i in ST if not kids[i]])
add('Starters before they evolve',1,'starter',[i for i in ST if not frm[i]])
add('Mythical Pokémon',1,'legend',MYTH)
FOS=L('Omanyte+,Kabuto+,Aerodactyl,Lileep+,Anorith+,Cranidos+,Shieldon+,Tirtouga+,Archen+,Tyrunt+,Amaura+,Dracozolt,Arctozolt,Dracovish,Arctovish')
add('Revived from fossils',1,'group',FOS)
UB=set(range(793,800))|set(range(803,807));add('Ultra Beasts',1,'group',UB)
add('Can Mega Evolve (Kanto)',2,'form',[i for i in L('Venusaur,Charizard,Blastoise,Beedrill,Pidgeot,Alakazam,Slowbro,Gengar,Kangaskhan,Pinsir,Gyarados,Aerodactyl,Mewtwo')],range(1,152))
for a,b,n in REG:add('Debuted in '+n,2 if n in('Kanto','Johto','Hoenn') else 3,'region',range(a,b+1))
add('Paradox Pokémon',1,'group',[i for i in ALL if genus[i]=='Paradox Pokémon'],L('Pecharunt'))
hand('Pikachu look-alikes',1,'group','Plusle,Minun,Pachirisu,Emolga,Dedenne,Togedemaru,Morpeko,Pawmi|Mimikyu|Pikachu+,Pawmo,Pawmot,Marill+,Tandemaus+,Skwovet+')
hand('Final stage of a pseudo-legendary line',1,'group','Dragonite,Tyranitar,Salamence,Metagross,Garchomp,Hydreigon,Goodra,Kommo-o,Dragapult,Baxcalibur||Slaking,Haxorus,Volcarona,Archaludon')
hand('Bird from the first routes',2,'group','Pidgey,Hoothoot,Taillow,Starly,Pidove,Fletchling,Pikipek,Rookidee,Wattrel|Spearow,Wingull,Natu|Pidgey+,Hoothoot+,Taillow+,Starly+,Pidove+,Fletchling+,Pikipek+,Rookidee+,Wattrel+,Doduo+,Murkrow,Farfetch\'d')
hand('Bug from the first routes',2,'group','Caterpie,Weedle,Wurmple,Sewaddle,Scatterbug,Grubbin,Blipbug,Tarountula|Ledyba,Spinarak,Kricketot,Venipede,Nymble,Burmy|Caterpie+,Weedle+,Wurmple+,Sewaddle+,Scatterbug+,Grubbin+,Blipbug+,Tarountula+,Ledyba+,Spinarak+,Kricketot+,Venipede+,Nymble+,Burmy+,Paras,Venonat')
hand('Furry critter from the first routes',2,'group','Rattata,Sentret,Zigzagoon,Bidoof,Patrat,Bunnelby,Yungoos,Skwovet,Lechonk|Lillipup,Poochyena,Wooloo,Nickit|Rattata+,Sentret+,Zigzagoon+,Bidoof+,Patrat+,Bunnelby+,Yungoos+,Skwovet+,Lechonk+,Lillipup+,Poochyena+,Wooloo+,Nickit+,Purrloin+,Whismur')
# ---------- type combinations
cmb=collections.defaultdict(set)
for i in ALL:
    if len(types[i])==2:cmb[tuple(sorted(types[i]))].add(i)
for k,v in cmb.items():
    if len({root(i) for i in v})>=6:add('Both %s and %s type'%(TN[k[0]],TN[k[1]]),2,'type',v)
# ---------- based on (tight core from the dive lists)
DROP={'horse':'Arceus','cat':'Mew,Raikou,Espeon,Solgaleo,Zeraora','dog':'Suicune,Entei,Smeargle,Zacian,Zamazenta,Okidogi,Yamper+','bear':'Munchlax+,Spinda','sheep':'Cobalion,Terrakion,Tapu Bulu,Whimsicott,Skiddo+','frog':'Bulbasaur+,Tadbulb+','turtle':'Shuckle,Terapagos','snake':'Dunsparce+,Onix+,Dratini,Dragonair,Zygarde','fox':'Eevee','monkey':'Darumaka+,Zarude,Munkidori,Vigoroth,Slaking,Oranguru','bird':'Yveltal,Tapu Koko,Iron Bundle,Psyduck+,Lugia','rodent':'Minccino+,Patrat+,Marill+,Cyndaquil+,Bidoof+','deer':'Virizion,Cobalion','bat':'Lunala,Gligar+','spider':'Gligar+,Dewpider+','crab':'Kabuto+,Corphish+,Clauncher+','squid':'Omanyte+,Nihilego','whale':'Popplio+,Finizen+,Kyogre','elephant':'Rhyhorn+,Hippopotas+,Great Tusk,Iron Treads','weapon':'Timburr+,Dhelmise,Klefki,Zacian,Zamazenta,Chien-Pao,Dragapult,Clawitzer,Remoraid,Genesect,Iron Valiant,Magmortar,Blastoise','toy':'Mimikyu,Stufful+,Hitmontop,Castform,Drifloon+','tree':'Tropius,Grotle,Torterra','space':'Clefairy+,Sunkern+,Umbreon,Espeon,Eternatus,Palkia,Volcarona,Celesteela','lizard':'Slowpoke+,Mudkip+,Koraidon,Miraidon,Wooper+,Scraggy+','machine':'Cyclizar,Koraidon,Miraidon,Dragapult,Carkol,Orbeetle,Celesteela','beetle':'Grubbin+,Genesect,Blipbug+','fish':'Eiscue,Tatsugiri','food':'Fidough+,Tatsugiri,Seedot+,Sunkern','object':'Unown,Regirock,Regice,Registeel,Spiritomb,Stakataka,Drifloon+,Mimikyu,Stonjourner,Beldum+,Porygon+,Duraludon+','flower':'Hoppip+,Ivysaur,Venusaur,Meganium,Maractus','gem':'Sableye,Stonjourner,Minior,Lunatone,Solrock,Terapagos,Regirock'}
NM=dict(cat=('cats',2),dog=('dogs or wolves',2),fox=('foxes',2),bear=('bears or pandas',2),monkey=('monkeys or apes',2),rodent=('mice, rats or squirrels',2),rabbit=('rabbits',2),horse=('horses or zebras',2),pig=('pigs or boars',2),sheep=('sheep, goats or cattle',3),frog=('frogs or toads',2),turtle=('turtles or tortoises',2),snake=('snakes',2),fish=('fish',2),bird=('birds',2),food=('food or drinks',2),object=('everyday objects',2),deer=('deer',3),bat=('bats',2),spider=('spiders or scorpions',2),moth=('butterflies, moths or caterpillars',2),beetle=('beetles or fireflies',3),crab=('crabs',3),squid=('squids, octopuses or jellyfish',2),whale=('whales or seals',3),lizard=('lizards or salamanders',3),croc=('crocodiles',2),elephant=('elephants',3),weapon=('weapons or armor',3),toy=('dolls or toys',3),mushroom=('mushrooms',2),flower=('flowers',2),tree=('trees',3),space=('the sun, moon or stars',3),gem=('rocks, salt or gems',3),machine=('machines or vehicles',3))
extra={'weapon':'Armarouge,Ceruledge','bear':'','crab':''}
for k,(n,d) in NM.items():
    dr=L(DROP.get(k,''));core=INS[k]-dr
    if len({root(i) for i in core})>=3 and len(core)>=5:add('Based on '+n,d,'based',core,INS[k])
# ---------- how they look and what they carry
hand('Have a flame burning on their body',2,'look','Charmander+,Ponyta+,Litwick+,Chimchar,Monferno,Infernape,Moltres,Quilava,Typhlosion,Magmar|Cyndaquil,Magmortar,Larvesta,Volcarona,Victini,Skeledirge,Crocalor,Marowak,Armarouge,Ceruledge,Delphox,Centiskorch|Arcanine,Houndoom,Ho-Oh,Heatran,Blaziken,Magby,Simisear,Darmanitan,Talonflame,Entei,Reshiram,Slugma+,Salandit+,Incineroar,Emboar,Flareon,Chi-Yu,Iron Moth,Gouging Fire,Carkol+,Gastly,Fuecoco,Numel+,Torchic+,Fennekin+,Turtonator,Volcanion,Blacephalon,Heatmor,Fletchling+,Torkoal,Zekrom,Mismagius,Growlithe,Charcadet','that has a flame burning on its body')
hand('Have more than one head',2,'look','Doduo,Dodrio,Exeggutor,Weezing,Zweilous,Hydreigon,Vanilluxe,Girafarig|Farigiraf,Dugtrio,Wugtrio,Binacle+,Iron Jugulis,Dipplin,Hydrapple,Exeggcute,Magneton,Magnezone,Combee,Koffing|Falinks,Klink+,Maushold,Tandemaus,Mawile,Cherubi,Dudunsparce,Vespiquen,Doublade,Metang,Metagross,Metapod,Roggenrola,Bellsprout,Dragapult,Drakloak,Slowbro,Slowking,Mantine,Tatsugiri,Comfey,Sandygast,Trevenant,Lumineon,Morelull,Shiinotic,Foongus,Amoonguss','with more than one head')
hand('Have only one eye',3,'look','Unown,Magnemite,Duskull,Dusclops,Dusknoir,Honedge,Aegislash,Rolycoly|Magneton,Magnezone,Doublade,Beldum,Meltan,Nosepass|Carkol,Coalossal,Staryu,Starmie,Cyclizar,Golurk,Golett,Drifblim,Metang,Porygon,Regirock,Regice,Registeel,Regieleki,Regidrago,Sandile,Rotom,Clobbopus,Klink+,Wugtrio,Dhelmise,Runerigus,Spiritomb,Solrock,Lunatone,Baltoy,Claydol,Deoxys,Minior,Poipole,Gimmighoul,Cosmoem,Chingling,Bellossom,Ariados,Melmetal,Guzzlord,Iron Treads,Voltorb+','with only one eye')
hand('Carry a shell on their back',2,'look','Squirtle,Wartortle,Blastoise,Magcargo,Torkoal,Lapras,Turtwig,Shuckle|Grotle,Torterra,Tirtouga+,Chewtle+,Turtonator,Crustle,Dwebble,Terapagos,Omanyte+,Shelmet,Slowbro,Slowking|Kabuto,Parasect,Paras,Clamperl,Shellder+,Bastiodon,Shieldon,Forretress,Pineco,Accelgor,Escavalier,Klawf,Kingler,Shellos+,Araquanid,Dewpider,Slugma,Sandaconda,Silicobra,Golisopod,Coalossal,Volcanion,Dewott,Oshawott,Samurott','that carries a shell on its back')
hand('Have a mustache or beard',3,'look','Alakazam,Kadabra,Probopass,Stoutland,Herdier,Grimmsnarl|Whiscash,Mamoswine,Piloswine,Oranguru,Drampa,Gurdurr,Conkeldurr,Dondozo,Braviary,Volcanion,Exploud,Furfrou,Hypno,Alomomola|Gyarados,Magikarp,Barboach,Milotic,Rayquaza,Dragalge,Watchog,Bouffalant,Pyroar,Heatran,Abra,Mr. Mime,Mr. Rime,Raichu,Lillipup,Gogoat,Skiddo,Shiftry,Typhlosion,Zamazenta,Suicune,Entei,Raikou,Dragonite,Tornadus,Thundurus,Landorus,Enamorus,Hariyama,Arboliva,Annihilape,Primeape,Regigigas,Relicanth,Poliwrath,Snorunt,Pawniard,Bisharp,Kingambit,Passimian','with a mustache or beard')
hand('Wear a belt',3,'look','Machoke,Machamp,Throh,Sawk,Incineroar|Machop,Kubfu,Urshifu,Hitmonlee,Pangoro|Hitmonchan,Hitmontop,Medicham,Meditite,Kommo-o,Passimian,Gallade,Buzzwole,Hariyama,Makuhita,Hawlucha,Blaziken,Conkeldurr,Lucario,Mienshao,Quaquaval,Cinderace,Annihilape,Scraggy,Scrafty,Bisharp,Samurott,Torracat')
hand('Eyes always look closed',3,'look','Abra,Cyndaquil,Snorlax,Musharna,Komala,Cosmoem|Typhlosion,Piloswine,Slakoth,Swinub,Wobbuffet,Hypno,Drowzee,Lunatone,Munna,Stufful|Wynaut,Miltank,Munchlax,Bronzong,Bronzor,Quilava,Stantler,Ninetales,Butterfree,Drampa,Hariyama,Throh,Sawk,Wooloo,Dubwool,Furfrou,Slaking,Pancham,Dewott,Shiinotic,Ralts,Kirlia,Gardevoir,Slowpoke+,Darkrai,Baltoy,Claydol,Solrock,Exeggutor,Exeggcute,Mamoswine,Raticate,Meganium,Venonat,Lickilicky,Lickitung,Swalot,Gulpin,Torkoal,Spinda,Smeargle,Mareep,Ampharos,Oddish,Bellossom,Hoppip+,Celebi,Sandshrew,Kadabra,Alakazam,Cosmog,Swablu,Altaria,Chimecho,Cresselia,Whiscash,Numel,Camerupt,Lapras,Audino,Swadloon,Leavanny,Metapod,Kakuna,Silcoon,Cascoon,Skiploom,Dunsparce,Dudunsparce,Fuecoco,Crocalor,Greedent,Skwovet,Yamper,Bidoof,Mudbray,Oranguru,Grumpig,Rillaboom,Mandibuzz,Diggersby,Jirachi,Shuckle,Wooper+,Quagsire,Clodsire,Hippopotas,Hippowdon,Toxtricity,Drifloon,Appletun,Alcremie,Milcery,Ferrothorn,Cottonee,Whimsicott,Foongus,Amoonguss,Carbink,Diancie,Shaymin,Dubwool')
hand('Pretend to be something else',3,'look','Sudowoodo,Ditto,Mimikyu,Foongus,Amoonguss,Voltorb,Zoroark,Stunfisk|Electrode,Zorua,Bonsly,Kecleon,Mew,Polteageist,Sinistea,Poltchageist,Sinistcha,Tatsugiri,Spinarak,Gholdengo,Gimmighoul,Pincurchin,Seedot,Exeggcute,Carnivine|Burmy+,Phantump+,Shuppet+,Pumpkaboo+,Cherrim,Snom,Leafeon,Leavanny,Swadloon,Sewaddle,Trevenant,Dhelmise,Toedscool+,Bramblin+,Sandygast+,Cacnea,Roselia,Smoliv,Rotom,Yamask,Cofagrigus,Runerigus,Klawf,Dwebble,Crustle,Binacle+,Stakataka,Inteleon,Drizzile,Sobble,Skrelp+,Feebas,Remoraid,Octillery,Lombre,Lotad,Nuzleaf,Shiftry,Golett,Golurk,Baltoy,Claydol,Honedge,Doublade,Aegislash,Bronzor,Bronzong,Magnemite,Pineco,Forretress,Scatterbug,Metapod,Kakuna,Applin+,Silicobra,Trapinch,Maractus,Petilil,Snorunt,Glalie,Vanillite+,Trubbish+,Komala,Geodude,Shelgon,Shuckle,Tynamo,Cutiefly,Nymble,Morgrem,Impidimp,Grimmsnarl,Hatterene,Oranguru,Mimejr,Mr. Mime,Wobbuffet,Smeargle,Porygon,Unown,Farigiraf,Girafarig,Banette,Snubbull')
hand('Hold an item in their sprite',2,'look','Cubone,Marowak,Kadabra,Alakazam,Farfetch\'d,Conkeldurr,Tinkatink,Tinkaton|Tinkatuff,Gurdurr,Timburr,Hypno,Sirfetch\'d,Delphox,Braixen,Chansey,Blissey,Happiny,Oranguru,Rabsca,Rellor,Yamask,Delibird,Samurott,Dewott,Leavanny,Roserade,Gallade,Passimian,Oshawott,Rillaboom,Grookey,Thwackey,Kleavor,Watchog,Pancham,Pangoro,Bewear,Shiftry,Ogerpon,Toxtricity,Bisharp,Kingambit,Pawniard,Comfey,Dhelmise,Mr. Rime,Swirlix,Munchlax,Greedent,Skwovet,Drifblim,Chimecho,Fennekin,Klefki,Gimmighoul,Gholdengo,Smeargle,Quaquaval,Meowscarada,Hoopa,Slowking,Arboliva,Lombre,Ludicolo,Vespiquen,Corsola,Zacian,Aegislash,Escavalier,Dewgong,Cramorant,Bombirdier,Raboot,Cinderace,Hawlucha,Spiritomb,Wobbuffet,Loudred,Palossand,Sandygast,Honchkrow,Mawile')
hand('Have tentacles',3,'look','Tentacool,Tentacruel,Octillery,Omastar,Omanyte,Frillish,Jellicent,Grapploct|Nihilego,Inkay,Malamar,Clobbopus,Toxapex,Mareanie,Clodsire,Deoxys|Lileep,Cradily,Carnivine,Tangela,Tangrowth,Toedscool+,Tynamo+,Goomy+,Kraken,Dhelmise,Remoraid,Staryu,Bellsprout+,Cacnea,Cthulhu,Pyukumuku,Kabuto,Anorith,Huntail,Gorebyss,Corsola,Cursola,Celesteela,Iron Moth,Pheromosa,Eternatus,Necrozma,Darkrai,Hatterene,Hattrem,Sylveon,Barbaracle,Binacle,Clamperl,Squirtle'.replace(',Kraken','').replace(',Cthulhu',''))
for i,n in {1:'just a head',11:'more than one creature'}.items():
    pass
add('Body is just a head (official body shape)',4,'shape',[i for i in ALL if SHAPE[i-1]==1],[i for i in ALL if SHAPE[i-1]==5])
add('Made of more than one body (official body shape)',4,'shape',[i for i in ALL if SHAPE[i-1]==11],L('Weezing,Koffing,Falinks,Exeggcute,Dugtrio,Doduo+,Mantine,Slowbro,Slowking,Magneton,Wugtrio,Dwebble,Kangaskhan,Maushold,Tandemaus,Binacle+,Drakloak,Dragapult'))
CN='red orange yellow green blue purple pink brown black gray white'.split();CK='ROYGBPKNXAW'
for k,n in zip(CK,CN):
    if n in('pink','purple','yellow','green','red','blue','black','white','orange'):
        core=[i for i in ALL if LOOK[i-1]==k and (n=='orange' or OFFC[int(sp[i]['color_id'])]==n)]
        blk=[i for i in ALL if k in LOOK[i-1] or (n!='orange' and OFFC[int(sp[i]['color_id'])]==n) or (n=='orange' and OFFC[int(sp[i]['color_id'])] in('red','yellow','brown'))]
        add('Mostly '+n,2,'color',core,blk)
# ---------- anime
hand('Ash\'s Kanto Pokémon in the anime',2,'anime','Pikachu,Butterfree,Pidgeot,Bulbasaur,Charizard,Squirtle,Krabby,Kingler,Muk,Tauros,Primeape,Snorlax,Lapras|Caterpie,Metapod,Pidgeotto,Charmander,Charmeleon,Raticate,Haunter|Pidgey,Spearow,Mankey,Grimer,Mr. Mime,Dragonair,Dragonite,Gengar,Beedrill')
hand('Ash\'s Johto Pokémon in the anime',2,'anime','Heracross,Bayleef,Chikorita,Quilava,Cyndaquil,Totodile,Noctowl,Phanpy,Donphan|Beedrill,Hoothoot,Larvitar|Aipom,Sentret,Pichu,Wobbuffet')
hand('Ash\'s Hoenn Pokémon in the anime',3,'anime','Treecko,Grovyle,Sceptile,Taillow,Swellow,Corphish,Torkoal,Snorunt,Glalie||Aipom,Ambipom,Phanpy,Donphan')
hand('Ash\'s Sinnoh Pokémon in the anime',3,'anime','Starly,Staraptor,Turtwig,Torterra,Chimchar,Infernape,Buizel,Gligar,Gliscor,Gible|Staravia,Grotle,Monferno,Aipom|Ambipom,Gabite,Garchomp,Azelf,Floatzel')
hand('Ash\'s Unova Pokémon in the anime',3,'anime','Pidove,Unfezant,Oshawott,Tepig,Pignite,Snivy,Scraggy,Leavanny,Palpitoad,Boldore,Krookodile|Tranquill,Sewaddle,Swadloon,Roggenrola,Sandile,Krokorok|Dewott,Samurott,Servine,Emboar,Scrafty,Tympole,Seismitoad,Gigalith,Meloetta')
hand('Ash\'s Kalos Pokémon in the anime',2,'anime','Greninja,Froakie,Talonflame,Fletchling,Hawlucha,Goomy,Goodra,Noibat,Noivern|Frogadier,Fletchinder,Sliggoo')
hand('Ash\'s Alola Pokémon in the anime',2,'anime','Rowlet,Rockruff,Lycanroc,Litten,Torracat,Incineroar,Meltan,Melmetal,Poipole,Naganadel|Cosmog,Solgaleo|Dartrix,Decidueye,Lunala,Cosmoem')
hand('On Ash\'s World Championship team',2,'anime','Pikachu,Dragonite,Gengar,Lucario,Sirfetch\'d,Dracovish|Riolu,Farfetch\'d|Mr. Mime,Charizard,Greninja,Sceptile')
hand('Misty\'s Pokémon in the anime',2,'anime','Goldeen,Staryu,Starmie,Horsea,Psyduck,Togepi,Togetic,Poliwag,Poliwhirl,Politoed,Corsola|Gyarados,Luvdisc,Azurill,Clauncher|Dewgong,Seel,Vaporeon,Marill,Togekiss','that Misty has had in the anime')
hand('Brock\'s Pokémon in the anime',2,'anime','Geodude,Onix,Steelix,Zubat,Crobat,Vulpix,Pineco,Forretress,Ludicolo,Marshtomp,Mudkip,Sudowoodo,Croagunk,Happiny|Golbat,Lotad,Lombre,Bonsly,Chansey,Blissey,Comfey|Graveler,Swampert,Ninetales','that Brock has had in the anime')
hand('May\'s Pokémon in the anime',3,'anime','Torchic,Combusken,Blaziken,Beautifly,Skitty,Munchlax,Wartortle,Glaceon,Venusaur|Wurmple,Silcoon,Bulbasaur,Squirtle,Eevee|Delcatty,Blastoise,Ivysaur')
hand('Dawn\'s Pokémon in the anime',3,'anime','Piplup,Buneary,Pachirisu,Ambipom,Mamoswine,Piloswine,Quilava,Togekiss|Swinub,Cyndaquil,Aipom,Buizel,Typhlosion|Prinplup,Empoleon,Lopunny')
hand('Iris\'s or Serena\'s Pokémon in the anime',3,'anime','Axew,Haxorus,Excadrill,Emolga,Dragonite,Fennekin,Braixen,Delphox,Pancham,Sylveon|Fraxure,Drilbur,Gible,Eevee|Pangoro,Gabite,Garchomp')
hand('Clemont\'s or Cilan\'s Pokémon in the anime',4,'anime','Pansage,Dwebble,Crustle,Stunfisk,Bunnelby,Heliolisk,Chespin,Luxray,Magneton,Dedenne|Basculin,Diggersby,Magnemite,Luxio|Simisage,Quilladin,Chesnaught,Shinx,Helioptile,Heliotisk'.replace(',Heliotisk',''))
hand('Jessie\'s Pokémon in the anime',2,'anime','Ekans,Arbok,Wobbuffet,Lickitung,Seviper,Dustox,Yanmega,Gourgeist,Mimikyu|Shellder,Wurmple,Cascoon,Magikarp,Yanma,Woobat,Frillish,Pumpkaboo,Mawile|Meowth,Bewear,Stufful,Pelipper,Morpeko')
hand('James\'s Pokémon in the anime',2,'anime','Koffing,Weezing,Victreebel,Growlithe,Cacnea,Chimecho,Carnivine,Mime Jr.,Yamask,Amoonguss,Inkay,Mareanie|Weepinbell,Magikarp,Gyarados,Hoppip,Morpeko|Meowth,Bellsprout,Foongus,Bewear,Pelipper')
hand('Ash\'s Alola classmates\' Pokémon in the anime',4,'anime','Turtonator,Popplio,Primarina,Brionne,Steenee,Tsareena,Togedemaru,Vikavolt,Charjabug|Marowak,Bounsweet,Vulpix,Charizard,Lapras,Eevee|Grubbin,Snowy,Ninetales,Sandygast,Magearna,Shaymin,Bruxish,Metang'.replace('Snowy,',''))
hand('Liko, Roy or Dot\'s Pokémon in Pokémon Horizons',3,'anime','Sprigatito,Floragato,Meowscarada,Fuecoco,Crocalor,Skeledirge,Quaxly,Tinkatink,Hatenna,Wattrel,Terapagos|Hattrem,Hatterene,Kilowattrel,Charcadet,Armarouge,Lucario,Quaxwell,Quaquaval,Tinkatuff,Tinkaton,Bounsweet,Wiglett,Oranguru|Rayquaza,Pikachu,Riolu,Ceruledge,Steenee,Tsareena,Wugtrio')
hand('Star in anime episodes that were banned or pulled from TV',3,'anime','Porygon,Dratini,Jynx,Tentacruel,Passimian|Tentacool|Jigglypuff,Skrelp,Dragalge,Ariados,Espeon,Ho-Oh,Pikachu,Pichu,Mewtwo,Dragonair,Porygon2,Porygon-Z,Whiscash,Barboach,Gastly,Haunter,Arcanine,Smoochum')
leg=','.join(DEX[i-1] for i in sorted(LEG))
hand('Named in the title of a Pokémon movie',2,'anime','Mewtwo,Jirachi,Deoxys,Lucario,Mew,Darkrai,Giratina,Arceus,Zoroark,Victini,Kyurem,Genesect,Diancie,Hoopa,Volcanion|Reshiram,Zekrom,Pikachu|'+leg+',Entei,Zorua','named in the English title of a Pokémon movie')
# Ash overall, for the dive
hand('ASHALL',9,'x','Pikachu+,Caterpie+,Pidgeotto,Pidgeot,Bulbasaur,Charmander+,Squirtle,Krabby+,Muk,Tauros,Primeape,Snorlax,Lapras,Raticate,Haunter,Heracross,Chikorita,Bayleef,Cyndaquil,Quilava,Totodile,Hoothoot+,Phanpy+,Beedrill,Larvitar,Treecko+,Taillow+,Corphish,Torkoal,Snorunt,Glalie,Aipom,Starly+,Turtwig+,Chimchar+,Buizel,Gligar+,Gible,Pidove+,Oshawott,Tepig,Pignite,Snivy,Scraggy,Sewaddle+,Palpitoad,Roggenrola,Boldore,Sandile+,Froakie+,Fletchling+,Hawlucha,Goomy+,Noibat+,Rowlet,Rockruff+,Litten+,Meltan+,Poipole+,Cosmog,Solgaleo,Dragonite,Gengar,Riolu+,Farfetch\'d+,Dracovish,Mr. Mime,Seaking,Buzzwole,Stakataka,Pheromosa','that Ash has owned in the anime (any stage he had it in)')
hand('TRALL',9,'x','Ekans+,Koffing+,Lickitung,Shellder,Seviper,Wurmple,Cascoon,Dustox,Magikarp+,Yanma+,Woobat,Frillish,Pumpkaboo+,Mawile,Mimikyu,Wobbuffet,Weepinbell,Victreebel,Growlithe,Cacnea,Hoppip,Carnivine,Yamask,Amoonguss,Inkay,Mareanie,Morpeko,Chimecho,Mime Jr.,Meowth','that Team Rocket\'s Jessie, James or Meowth has had in the anime (Meowth counts too)')
hand('MDALL',9,'x','Torchic+,Wurmple,Silcoon,Beautifly,Skitty,Bulbasaur,Venusaur,Munchlax,Squirtle,Wartortle,Eevee,Glaceon,Piplup,Buneary,Pachirisu,Buizel,Aipom+,Swinub+,Cyndaquil+,Togekiss','that May or Dawn has had in the anime')
# ---------- games
hand('Playable fighters in Super Smash Bros.',2,'games','Pikachu,Jigglypuff,Pichu,Mewtwo,Squirtle,Ivysaur,Charizard,Lucario,Greninja,Incineroar||Bulbasaur,Charmander,Venusaur,Wartortle,Blastoise','that\'s a playable fighter in Super Smash Bros. (any game)')
hand('Playable fighters in Pokkén Tournament',4,'games','Machamp,Gardevoir,Weavile,Suicune,Gengar,Blaziken,Sceptile,Garchomp,Braixen,Chandelure,Darkrai,Scizor,Croagunk,Empoleon,Decidueye,Aegislash|Lucario,Pikachu,Charizard,Mewtwo,Blastoise','that\'s a playable fighter in Pokkén Tournament or its DX version')
hand('On the box of a main series game',2,'games','Charizard,Blastoise,Venusaur,Ho-Oh,Lugia,Suicune,Groudon,Kyogre,Rayquaza,Dialga,Palkia,Giratina,Reshiram,Zekrom,Xerneas,Yveltal,Solgaleo,Lunala,Necrozma,Zacian,Zamazenta,Koraidon,Miraidon|Pikachu,Eevee,Kyurem,Arceus,Zygarde|'+leg+',Decidueye,Lucario,Gengar','that\'s on the box of a main series game')
hand('On Champion Cynthia\'s team in the Sinnoh games',3,'games','Spiritomb,Garchomp,Lucario,Milotic,Togekiss,Roserade,Gastrodon||Eelektross,Braviary,Glaceon,Porygon-Z,Riolu,Gible,Gabite,Shellos,Roselia,Togetic')
hand('On Champion Steven\'s team in Ruby and Sapphire',4,'games','Metagross,Skarmory,Claydol,Aggron,Cradily,Armaldo||Carbink,Aerodactyl,Beldum,Metang,Diancie,Lairon,Aron,Excadrill,Archeops,Cranidos,Bronzong,Lileep,Anorith,Baltoy')
hand('On Lance\'s team in the Kanto or Johto games',3,'games','Dragonite,Gyarados,Aerodactyl,Charizard,Dragonair||Salamence,Altaria,Kingdra,Haxorus,Hydreigon,Flygon,Ampharos,Tyranitar,Dratini,Seadra,Garchomp,Lapras')
hand('On Red\'s team atop Mt. Silver',2,'games','Pikachu,Espeon,Snorlax,Venusaur,Charizard,Blastoise,Lapras')
hand('On Leon\'s team in Sword and Shield',3,'games','Charizard,Aegislash,Dragapult,Haxorus,Seismitoad,Mr. Rime,Rhyperior|Rillaboom,Cinderace,Inteleon|Kingdra,Dragonite')
hand('Used by Giovanni in the games',3,'games','Persian,Nidoqueen,Nidoking,Rhyhorn,Dugtrio,Kangaskhan||Onix,Rhydon,Rhyperior,Honchkrow,Mewtwo,Beedrill,Golem,Cloyster,Garchomp,Tyranitar,Kingler,Machamp,Marowak,Meowth,Diglett,Murkrow,Excadrill,Hippowdon,Dugtrio,Sandslash,Mamoswine')
hand('Kanto Gym Leaders\' aces in Red and Blue',2,'games','Onix,Starmie,Raichu,Vileplume,Weezing,Alakazam,Arcanine,Rhydon||Pikachu,Venomoth,Rapidash,Victreebel,Tangela,Muk,Dugtrio,Nidoking,Nidoqueen,Geodude,Staryu')
hand('Johto Gym Leaders\' aces in Gold and Silver',3,'games','Pidgeotto,Scyther,Miltank,Gengar,Poliwrath,Steelix,Piloswine,Kingdra||Pidgeot,Primeape,Clefairy,Dragonair,Seel,Dewgong,Pidgey')
hand('Hoenn Gym Leaders\' aces in Ruby and Sapphire',4,'games','Nosepass,Makuhita,Torkoal,Slaking,Altaria,Milotic||Magneton,Manectric,Solrock,Lunatone,Vigoroth,Skarmory,Hariyama,Kingdra,Whiscash,Wailord,Voltorb,Electrode')
hand('Used by Team Galactic in Diamond and Pearl',4,'games','Croagunk,Toxicroak,Glameow,Purugly,Stunky,Skuntank,Weavile,Bronzor,Bronzong||Zubat+,Murkrow+,Gyarados,Houndour+,Wurmple+,Sneasel,Kadabra,Uxie,Mesprit,Azelf,Dusclops')
hand('Used by Team Aqua or Team Magma',3,'games','Poochyena,Mightyena,Carvanha,Sharpedo,Numel,Camerupt,Zubat,Golbat||Crobat,Grimer+,Koffing+,Baltoy+,Kyogre,Groudon')
# ---------- folklore, music, sport
hand('Based on creatures from Japanese folklore',4,'based','Ninetales,Golduck,Shiftry,Froslass,Whiscash,Dunsparce|Lombre,Lotad,Ludicolo,Drowzee,Hypno,Mawile,Vulpix,Psyduck,Nuzleaf,Barboach,Dudunsparce,Snorunt,Toxicroak,Tornadus,Thundurus,Landorus,Ogerpon,Okidogi,Munkidori,Fezandipiti,Pecharunt|Dusknoir,Dusclops,Duskull,Gengar,Banette,Yamask,Chandelure,Litwick,Lampent,Basculegion,Enamorus,Polteageist,Sinistcha,Poltchageist,Jynx,Smoochum,Absol,Dhelmise,Mismagius,Misdreavus,Delphox,Zoroark,Zorua,Musharna,Munna,Beheeyem,Raikou,Entei,Suicune,Ho-Oh,Linoone,Obstagoon,Slowbro,Sableye,Haunter,Gastly,Decidueye,Greninja,Houndstone,Ninetails,Primeape,Tangrowth,Hariyama,Phantump,Trevenant,Trubbish,Gothitelle,Espeon,Umbreon,Raichu,Emolga,Typhlosion,Meowth,Sentret,Furret,Kecleon,Whimsicott,Milotic,Gyarados,Magikarp,Seaking,Celebi,Alakazam,Kadabra,Tapu Koko,Oranguru,Incineroar,Ceruledge,Armarouge,Golett,Golurk,Wo-Chien,Chien-Pao,Ting-Lu,Chi-Yu,Dragonair,Rayquaza,Tatsugiri,Bruxish,Mimikyu,Spiritomb,Cofagrigus,Runerigus'.replace(',Ninetails',''),'based on a creature from Japanese folklore')
hand('Known for music or singing',2,'theme','Jigglypuff,Kricketune,Chatot,Meloetta,Toxtricity,Rillaboom,Primarina,Skeledirge|Wigglytuff,Loudred,Exploud,Chimecho,Kricketot,Brionne,Popplio,Altaria,Igglybuff,Thwackey,Grookey,Bellossom,Ludicolo,Maractus,Obstagoon,Politoed,Toxel,Poliwag|Whismur,Noivern,Noibat,Lapras,Fuecoco,Crocalor,Swablu,Chingling,Clefairy+,Oricorio,Quaquaval,Bronzong,Kommo-o,Hatterene,Aromatisse,Pyroar,Lopunny,Comfey,Smoochum,Jynx,Mesprit,Celebi,Cacturne,Mr. Rime,Mr. Mime,Eelektross,Rotom,Porygon,Pidove,Unfezant,Miltank,Roaring Moon,Scream Tail,Flutter Mane,Raging Bolt,Zubat,Purugly,Togepi,Hoothoot,Noctowl,Spritzee,Audino,Flygon,Sylveon,Vespiquen,Meowstic','known for music, singing or dancing')
hand('Based on athletes or martial artists',3,'based','Hitmonlee,Hitmonchan,Hitmontop,Throh,Sawk,Hariyama,Passimian,Cinderace,Hawlucha,Incineroar|Machop+,Makuhita,Poliwrath,Medicham,Meditite,Tyrogue,Mienshao,Mienfoo,Urshifu,Kubfu,Crabominable,Scorbunny,Raboot,Buzzwole,Heracross|Falinks,Annihilape,Mankey,Primeape,Blaziken,Conkeldurr+,Riolu,Lucario,Pheromosa,Kommo-o,Grapploct,Clobbopus,Infernape,Quaquaval,Crabrawler,Bewear,Pangoro,Breloom,Krookodile,Electivire,Rillaboom,Gallade,Sirfetch\'d,Sudowoodo,Croagunk,Toxicroak,Inteleon,Greninja,Samurott,Pancham,Scrafty,Scraggy,Emboar,Pignite,Decidueye,Gurdurr,Marshadow,Zeraora,Iron Hands','based on an athlete or martial artist')
hand('Regional bug, ninja or insect that changes fast',9,'x','')
# ---------- evolution
def frm_where(f):return {int(r['evolved_species_id']) for r in ev if int(r['evolved_species_id'])<=1025 and f(r)}
tr=frm_where(lambda r:trg[r['evolution_trigger_id']]=='trade')
def evol(n,d,targets,both=True):
    t=set(targets);core={frm[i] for i in t};add(n,d,'evo',core,t)
trp={frm[i] for i in tr}
add('Come from a trade evolution',2,'evo',tr,trp)
STN=dict(fire='Fire',water='Water',thunder='Thunder',leaf='Leaf',moon='Moon',sun='Sun',shiny='Shiny',dusk='Dusk',dawn='Dawn')
sd=collections.defaultdict(set)
for r in ev:
    if trg[r['evolution_trigger_id']]=='use-item' and int(r['evolved_species_id'])<=1025:sd[items.get(r['trigger_item_id'],'')].add(int(r['evolved_species_id']))
for k,n in STN.items():
    t=sd[k+'-stone']-L('Electrode')
    if len(t)>=4:add('Come from using a %s Stone'%n,2 if k in('fire','water','thunder','leaf','moon') else 3,'evo',t,{frm[i] for i in t})
fr=frm_where(lambda r:r['minimum_happiness'] not in('','0'));add('Evolved through friendship',2,'evo',fr,{frm[i] for i in fr})
nt=frm_where(lambda r:r['time_of_day'] in('night','dusk'));NX=L('Rattata,Cubone,Linoone,Eevee,Milcery,Rockruff')
add('Can only evolve at night',4,'evo',{frm[i] for i in nt}-NX,NX|nt|frm_where(lambda r:r['time_of_day']!=''))
mv=frm_where(lambda r:r['known_move_id'] not in('','0'));add('Evolve by knowing a certain move',4,'evo',{frm[i] for i in mv},mv)
lv={}
for r in ev:
    e=int(r['evolved_species_id'])
    if e<=1025 and r['minimum_level'] not in('','0'):lv[frm[e]]=max(lv.get(frm[e],0),int(r['minimum_level']))
add('Don\'t evolve until level 50 or later',4,'evo',[i for i,v in lv.items() if v>=50],[i for i,v in lv.items() if 45<=v<50])
add('Can evolve into more than one Pokémon',2,'evo',[i for i in ALL if len(kids[i])>1])
gen={i:int(sp[i]['generation_id']) for i in ALL}
lat=[i for i in ALL if frm[i] and gen[i]>gen[frm[i]]]
add('Evolutions added in a later generation than the Pokémon they evolve from',3,'evo',lat,[i for i in ALL if any(gen[k]!=gen[i] for k in kids[i])])
add('Middle stage of a three-stage line',2,'evo',[i for i in ALL if frm[i] and kids[i]])
nv=[i for i in ALL if not frm[i] and not kids[i]]
add('Never evolve (and aren\'t Legendary)',3,'evo',[i for i in nv if i not in LEG and i not in UB and genus[i]!='Paradox Pokémon'],nv)
# ---------- forms
for w,n in (('alola','an Alolan'),('galar','a Galarian'),('hisui','a Hisuian'),('gmax','a Gigantamax')):
    f=forms(w)-(L('Pikachu') if w=='alola' else set())
    if len(f)>=8:add('Have %s form'%n,2 if w!='gmax' else 3,'form',f,L('Pikachu') if w=='alola' else L('Urshifu,Melmetal') if w=='gmax' else ())
hand('Have several colors or patterns of the same Pokémon',3,'form','Shellos,Gastrodon,Burmy,Basculin,Vivillon,Flabébé,Minior,Squawkabilly,Alcremie|Floette,Florges,Furfrou,Oricorio,Tatsugiri,Wormadam,Deerling,Sawsbuck|Unown,Spinda,Pikachu,Castform,Cherrim,Rotom,Maushold,Dudunsparce,Pumpkaboo,Gourgeist,Morpeko,Scatterbug,Spewpa,Toxtricity,Indeedee,Meowstic,Unfezant,Frillish,Jellicent,Pyroar,Magearna,Zarude,Koraidon,Miraidon,Tauros')
# ---------- gender
gd={i:int(sp[i]['gender_rate']) for i in ALL}
add('Always female',3,'gender',[i for i in ALL if gd[i]==8]);add('Always male',3,'gender',[i for i in ALL if gd[i]==0])
add('Have no gender (and aren\'t Legendary)',3,'gender',[i for i in ALL if gd[i]==-1 and i not in LEG and i not in UB and genus[i]!='Paradox Pokémon'],[i for i in ALL if gd[i]==-1])
add('Male and female look clearly different',3,'gender',L('Hippowdon,Unfezant,Frillish,Jellicent,Pyroar,Meowstic,Indeedee,Oinkologne'),[i for i in ALL if sp[i]['has_gender_differences']=='1']+list(L('Nidoran-F+,Nidoran-M+,Volbeat,Illumise,Basculegion,Combee,Vespiquen,Kirlia+')))
# ---------- size and stats
add('Weigh under 1 kg',3,'size',[i for i in ALL if wt[i]<10],[i for i in ALL if wt[i]==10])
add('Weigh over 400 kg',3,'size',[i for i in ALL if wt[i]>4000],[i for i in ALL if 3800<wt[i]<=4000])
add('Taller or longer than 5 m',3,'size',[i for i in ALL if ht[i]>50],[i for i in ALL if 45<ht[i]<=50])
add('Shorter than 0.3 m',4,'size',[i for i in ALL if ht[i]<3])
add('Base Speed of 130 or higher',4,'stat',[i for i in ALL if st[i][5]>=130]);add('Base Speed of 20 or lower',4,'stat',[i for i in ALL if st[i][5]<=20])
add('Base HP of 140 or higher',4,'stat',[i for i in ALL if st[i][0]>=140]);add('Base Defense of 150 or higher',4,'stat',[i for i in ALL if st[i][2]>=150]);add('Base Attack of 145 or higher',4,'stat',[i for i in ALL if st[i][1]>=145])
# ---------- egg groups
for k,n in {1:'Monster',2:'Water 1',4:'Flying',6:'Fairy',8:'Human-Like',9:'Water 3',10:'Mineral',11:'Amorphous',12:'Water 2',14:'Dragon'}.items():
    if k in(6,8,9,10,11,12,14):add('In the %s Egg Group'%n,4,'egg',[i for i in ALL if k in egg[i]])
# ---------- abilities
for a,n in (('levitate','Levitate'),('sturdy','Sturdy'),('intimidate','Intimidate'),('swift-swim','Swift Swim'),('chlorophyll','Chlorophyll'),('static','Static'),('flame-body','Flame Body'),('pickup','Pickup'),('technician','Technician'),('huge-power','Huge Power'),('synchronize','Synchronize')):
    s=[i for i in ALL if a in ab[i]]
    if len({root(i) for i in s})>=6:add('Can have the Ability '+n,4,'ability',s)
add('Change the weather when they enter battle',3,'ability',[i for i in ALL if ab[i]&{'drizzle','drought','sand-stream','snow-warning'}],L('Koraidon,Rayquaza,Groudon,Kyogre,Castform,Miraidon'))
# ---------- names
nm={i:norm(DEX[i-1]) for i in ALL}
def nmc(n,d,f,block=()):
    s=[i for i in ALL if f(nm[i])]
    if len({root(i) for i in s})>=4 and len(s)>=4:add(n,d,'name',s,block)
nmc('"King" is hiding in the name',3,lambda x:'king' in x);nmc('"Chu" is hiding in the name',2,lambda x:'chu' in x)
nmc('"Bat" is hiding in the name',2,lambda x:'bat' in x);nmc('"Rat" is hiding in the name',4,lambda x:'rat' in x);nmc('"Cat" is hiding in the name',4,lambda x:'cat' in x)
nmc('"Ant" is hiding in the name',4,lambda x:'ant' in x);nmc('"Moo", "Baa" or another animal sound',9,lambda x:False)
nmc('"Bee" is hiding in the name',3,lambda x:'bee' in x);nmc('"Mime", "Mew" or "Me" starts the name',9,lambda x:False)
nmc('"Star" starts the name',9,lambda x:x.startswith('star'));nmc('Names start with "Tox"',3,lambda x:x.startswith('tox'))
nmc('Names start with "Dra"',3,lambda x:x.startswith('dra'));nmc('Names end in "gon"',3,lambda x:x.endswith('gon'))
nmc('Names start with "Sw"',3,lambda x:x.startswith('sw'));nmc('Names end in "oo"',3,lambda x:x.endswith('oo') and not x.endswith('moo'),L('Jangmo-o+'))
nmc('"Ice" is hiding in the name',4,lambda x:'ice' in x);nmc('"Man" is hiding in the name',4,lambda x:'man' in x);nmc('"Pan" is hiding in the name',4,lambda x:'pan' in x)
nmc('"Lead", "Iron" or "Tin" is in the name',9,lambda x:False)
for l in 'jquxyzo':nmc('Names start with '+l.upper(),3,lambda x,l=l:x.startswith(l))
nmc('Only four letters in the name',3,lambda x:len(x)==4,L('Mew,Muk'));nmc('Names start and end with the same letter',4,lambda x:x[0]==x[-1])
nmc('Names that are palindromes (same backward)',3,lambda x:x==x[::-1])
nmc('"Oo" in the middle of the name',9,lambda x:False);nmc('Two double letters in the name',4,lambda x:len(re.findall(r'(.)\1',x))>=2)
nmc('"X" is somewhere in the name',9,lambda x:'x' in x)
hand('Names that are real English words',3,'name','Ditto,Scraggy,Persian,Golem,Gloom,Electrode,Haunter,Mew,Slaking|Klang|Klink,Paras,Unown,Muk,Hypno,Natu,Fearow,Bombirdier,Abra,Exploud,Loudred,Seel,Onix,Jynx,Sawk,Throh,Drowzee,Spinda,Trapinch,Skitty,Pawmot,Honedge,Shiftry,Crustle,Flittle,Staravia,Stunky,Crabrawler,Raticate,Glimmet,Clobbopus,Falinks,Absol,Type Null,Dedenne,Machop,Kingler,Eternatus,Kingambit,Swalot,Weedle,Marill,Pidgey,Shelmet,Rookidee,Fletchling,Dottler,Varoom,Spewpa,Snivy,Morpeko,Grapploct,Gallade,Metang,Tangela,Pineco,Volbeat,Miltank')
hand('Names that sound like a real word',4,'name','Seel,Jynx,Onix,Muk,Unown,Klink,Sawk|Drowzee,Fearow,Absol,Loudred|Ditto,Scraggy,Persian,Golem,Gloom,Electrode,Haunter,Mew,Slaking,Klang,Throh,Natu,Exploud,Hypno,Abra,Paras,Swalot,Machop,Marill,Seedot,Metang,Raichu,Skarmory,Wooper,Wailord,Wailmer,Buizel,Volbeat,Miltank,Eevee,Honedge,Stunky,Snivy,Weedle,Kingler,Shiftry,Crustle,Trapinch,Spewpa,Bisharp,Pawniard,Glalie,Regice,Kecleon,Pidgey,Beedrill,Tyrogue,Wormadam,Zorua,Meowth,Purugly,Archen,Axew,Litwick,Lampent,Ferrothorn,Golett,Mienfoo,Heatmor,Durant,Bombirdier,Falinks,Applin,Dreepy,Boltund,Nickit,Sizzlipede,Rolycoly,Carkol,Eiscue,Pincurchin,Varoom,Cyclizar,Koffing,Weezing,Poliwag,Ponyta,Horsea,Goldeen,Seaking,Pinsir,Tauros,Vileplume,Shellder,Cloyster,Grimer,Victini,Pyroar,Bergmite,Swirlix,Slurpuff,Pangoro,Quilava,Slugma,Sneasel,Swinub')
for g,n in (('Mouse Pokémon',2),('Dragon Pokémon',3),('Fox Pokémon',2),('Poison Pin Pokémon',4),('Mushroom Pokémon',3),('Flame Pokémon',4),('Balloon Pokémon',4),('Puppy Pokémon',3)):
    s=[i for i in ALL if genus[i]==g];w=g.split()[0]
    add('Called the "%s" in the Pokédex'%g,n,'genus',s,[i for i in ALL if w.lower() in genus[i].lower()]+(list(INS['rodent']) if w=='Mouse' else list(INS['fox']) if w=='Fox' else list(INS['mushroom']) if w=='Mushroom' else []))
C=[c for c in C if c['d']<9 or c['q']]
if __name__=='__main__':
    c=collections.Counter(x['d'] for x in C);print(len(C),dict(c))
    for x in C:
        r=len({root(i) for i in x['core']});print(x['d'],x['f'],x['n'],len(x['core']),r,'' if len(x['core'])>12 else [DEX[i-1] for i in sorted(x['core'])])
