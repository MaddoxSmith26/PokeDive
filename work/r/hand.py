import json,re
from rank import D,sc
from bisect import bisect_left
def P(t):
    o={}
    for g in t.replace('\n',' ').split(';'):
        if g.strip():
            p,ns=g.strip().split(':',1)
            for n in ns.split(','):o[n.strip()]=float(p)
    return o
MV=P("""91:Thunder;89:Tackle;84:Earthquake,Fly,Psychic;83:Surf,Thunderbolt;81:Ice Punch;80:Fire Punch,Ice Beam;78:Thunder Punch,Toxic;75:Water Gun;74:Dig;73:Quick Attack;72:Cut,Hyper Beam;71:Thunder Wave;70:Rain Dance,Swords Dance;69:Blizzard,Flash,Sleep Powder,Sunny Day,Waterfall;67:Bubble Beam,Solar Beam;66:Rock Slide,Rock Smash;65:Fire Blast,Mega Drain,Thunder Fang;64:Sandstorm,Spikes;63:Dive,Explosion,Toxic Spikes;62:Body Slam,Hail,Rest,Thunder Shock;61:Self-Destruct,Spore,Strength;60:Hypnosis,Rage;59:Reflect,Sing;58:Light Screen,Spark;57:Aqua Jet,Charge;56:Dragon Rage,Stealth Rock;55:Shadow Sneak;54:Double Team,Extreme Speed,Mach Punch,Whirlpool;53:Mega Punch,Volt Tackle;52:Counter,Hurricane;51:Electro Ball,Fissure;50:Bullet Punch,Mega Kick,Whirlwind;49:Electric Terrain,Teleport,Volt Switch;48:Bounce,Electroweb,Fake Out,Grassy Terrain,Metronome,Seismic Toss,Sheer Cold,Sucker Punch;47:Double-Edge,Guillotine,Tri Attack;46:Drain Punch,Horn Drill,Sky Attack,Substitute,Water Shuriken;45:Moonlight,Psychic Terrain,Shadow Punch,Take Down;44:Dream Eater,Ice Shard,Rock Climb,Swift;43:Bide,Nuzzle,Phantom Force,Psywave,Sticky Web;42:Aurora Veil,Focus Punch,Geomancy,Misty Terrain;41:Dark Void,Pay Day,Yawn;40:Baby-Doll Eyes,Weather Ball;39:Discharge,Feint,Growth,Soft-Boiled,Zap Cannon;38:Charge Beam,Defog,Power-Up Punch,Wild Charge;36:Dynamic Punch,Grassy Glide,Mimic,Synthesis;35:Dizzy Punch,Egg Bomb,Shadow Force;34:Razor Wind,Solar Blade;33:Accelerock,Comet Punch,First Impression,Fusion Bolt,Grass Whistle,Magnet Rise,Shock Wave,Submission;32:Lovely Kiss,Meteor Beam,Skull Bash;30:Memento,Vacuum Wave;29:Healing Wish,Morning Sun,Snowscape,Thunderclap;28:Lunar Dance;27:Bolt Strike,Electro Drift,Jet Punch;26:Electro Shot;25:Dire Claw,Misty Explosion,Sky Drop,Stone Axe;24:Chilly Reception,Plasma Fists;23:Bleakwind Storm,Ceaseless Edge,Final Gambit,Overdrive,Parabolic Charge,Relic Song,Shore Up,Thunder Cage,Zing Zap,Zippy Zap;22:Freeze Shock,Hydro Steam;21:Bolt Beak;20:Aura Wheel,Double Shock,Ice Burn;18:Eerie Impulse,Supercell Slam;17:Ion Deluge,Rising Voltage,Upper Hand,Wildbolt Storm;14:Electrify""")
MV['Sandsear Storm']=21
AB=P("""86:Levitate;80:Wonder Guard;77:Drizzle,Drought;74:Flame Body,Static;73:Guts;72:Flash Fire;71:Lightning Rod,Water Absorb;70:Chlorophyll;66:Cute Charm;64:Sand Stream;63:Snow Warning;62:Poison Point,Volt Absorb;60:Run Away;59:Dry Skin;58:Rough Skin;55:Effect Spore,Synchronize;52:Storm Drain;50:Adaptability,Inner Focus;49:Aftermath,Snow Cloak;45:Mummy;44:Anticipation;43:Grassy Surge,Iron Barbs,Magic Bounce,Pixilate;42:Electric Surge,Ice Body;39:Hydration,Misty Surge,Psychic Surge;35:Delta Stream;31:Primordial Sea;29:Desolate Land,Leaf Guard;26:Pickpocket;24:Gooey;13:Wandering Spirit;10:Perish Body;7:Tangling Hair""")
BE=P("""95:Oran,Pecha;93:Sitrus;92:Rawst;91:Cheri;89:Lum;88:Leppa;86:Chesto;81:Persim;79:Aspear,Razz;75:Pinap;74:Nanab;61:Pomeg;60:Enigma,Rindo;59:Liechi;57:Kelpsy;56:Bluk,Grepa,Tamato;55:Wiki;54:Roseli;53:Iapapa,Mago,Occa,Passho,Yache;49:Chople;48:Salac,Shuca,Wacan;47:Chilan,Payapa,Starf;46:Coba,Colbur,Haban;44:Qualot;43:Babiri,Charti,Figy,Watmel;42:Tanga;41:Hondew,Micle;37:Custap,Kasib;36:Aguav;35:Nomel;34:Kee;33:Durin,Kebia;32:Ganlon,Petaya;31:Apicot,Magost;28:Belue,Maranga,Rowap;27:Lansat,Wepear;26:Cornn;24:Jaboca,Pamtre;23:Hopo;21:Rabuta;19:Spelon""")
BE={k+' Berry':v for k,v in BE.items()}
IT=P("""98:Poké Ball;96:Ultra Ball;95:Great Ball;94:Master Ball;85:Potion;81:Super Potion;80:Hyper Potion;75:Max Potion;74:Quick Ball;73:Safari Ball,Bicycle;72:Net Ball;70:Full Restore;69:Dusk Ball;68:Love Ball;66:Antidote,Premier Ball,Fire Stone;65:Burn Heal;64:Revive,Water Stone;63:Full Heal,Heavy Ball,Max Revive,Leaf Stone,Thunder Stone;61:Dive Ball;60:Timer Ball;58:Paralyze Heal,Moon Stone;57:Iron,Charcoal;56:Awakening,Nest Ball;55:Heal Ball,Ice Heal,Luxury Ball,Old Rod;54:Friend Ball,Super Rod;52:Moon Ball,Leftovers,Town Map;51:Good Rod;50:Sun Stone;49:Fast Ball,Protein;48:PP Up,Metal Coat,Mystic Water;47:Fresh Water,Lemonade,Black Glasses,Dawn Stone;46:HP Up,Choice Band;45:Carbos,Choice Specs,Focus Band,King's Rock,Poké Flute;44:Beast Ball,Repeat Ball,Ice Stone;43:Calcium,Lure Ball,Soda Pop,Helix Fossil;42:Shiny Stone,Silk Scarf;41:Zinc,Miracle Seed;40:Level Ball,Dome Fossil,Light Ball,Magmarizer;39:Lava Cookie,Magnet,Never-Melt Ice;38:Cherish Ball;37:Moomoo Milk,Black Sludge,Hard Stone,Life Orb,Sharp Beak,Up-Grade;36:Old Amber,Shell Bell,Twisted Spoon;35:Dragon Fang,Acro Bike,Mach Bike;34:PP Max,Black Belt,Air Balloon,Dragon Scale,Flame Plate,Reaper Cloth,Claw Fossil;33:Eviolite,Silph Scope,Root Fossil;32:Dream Ball,Assault Vest,Dubious Disc,Poison Barb,Rocky Helmet;31:Revival Herb,Expert Belt;30:Park Ball,Draco Plate,Spell Tag,Big Root;29:Earth Plate,Lustrous Orb,Mind Plate,Protector,White Herb;28:Berry Juice,Deep Sea Scale,Deep Sea Tooth,Pixie Plate;27:Old Gateau,Adamant Orb,Griseous Orb,Insect Plate,Silver Powder,Skull Fossil;26:Electirizer,Itemfinder,Stone Plate;25:Vs. Seeker,Splash Plate,Spooky Plate,Weakness Policy;24:Sport Ball,Fist Plate;23:Casteliacone,Rage Candy Bar,Sacred Ash,Iron Plate,Zap Plate;22:Jaw Fossil,Meadow Plate,Muscle Band,Sky Plate,Toxic Plate,Thick Club;21:Energy Powder,Armor Fossil;20:Dread Plate,Soul Dew,Wise Glasses,Metronome;19:Heal Powder,Plume Fossil;18:Icicle Plate,Safety Goggles,Rose Incense,Wave Incense;17:Mental Herb,Sail Fossil,Roller Skates;16:Prism Scale,Fossilized Fish;15:Go-Goggles,Cover Fossil,Fossilized Bird,Whipped Dream,Odd Incense;14:Big Malasada,Devon Scope,Sachet,Explorer Kit;13:Rock Incense;12:Poké Radar,Fossilized Dino;11:Rotom Bike;10:Protective Pads,Ride Pager;9:Shalour Sable;7:Sweet Heart;4:Sea Incense;3:Max Honey;2:Heavy-Duty Boots,Lumiose Galette""")
GEN=[(1,151),(152,251),(252,386),(387,493),(494,649),(650,721),(722,809),(810,898),(899,905),(906,1025)]
RG=dict(zip('Kanto Johto Hoenn Sinnoh Unova Kalos Alola Galar Hisui Paldea'.split(),[sum(sc[a-1:b])/(b-a+1) for a,b in GEN]))
import rank
RG=dict(zip(RG,[sum(rank.R[D[i-1]] for i in range(a,b+1))/(b-a+1) for a,b in GEN]));print('region recall',{k:round(v) for k,v in RG.items()})
SP={n:sc[i] for i,n in enumerate(D)};SP.update({'Hisuian '+n:SP[n] for n in('Arcanine','Lilligant','Electrode','Avalugg','Voltorb')})
resist='Flame Splash Zap Draco Meadow Icicle Earth Sky Spooky Mind Iron Dread Fist Toxic Stone Insect Pixie'.split()
ADD={'Name an Electric-type move':'Thunderclap,Electric Terrain,Fusion Bolt,Electro Drift,Electro Shot,Overdrive,Thunder Cage,Zippy Zap,Bolt Beak,Aura Wheel,Double Shock,Supercell Slam,Ion Deluge,Rising Voltage,Wildbolt Storm',
'Name a type of Poké Ball':'Level Ball,Park Ball','Name a Berry':','.join(BE),
'Name a priority attack that strikes first (like Quick Attack)':'Upper Hand,Zippy Zap',
'Name a healing item (HP, status or revival)':'Casteliacone,Big Malasada,Shalour Sable,Lumiose Galette,Sweet Heart,Max Honey,Oran Berry,Sitrus Berry,Lum Berry',
'Name a Key Item for getting around or finding things (bikes, rods, scopes)':'Roller Skates,Rotom Bike,Explorer Kit,Ride Pager',
'Name a held item that boosts the power of attacks':'Metronome,Light Ball,Thick Club,Rose Incense,Wave Incense,Odd Incense,Rock Incense,Sea Incense,'+','.join(p+' Plate' for p in resist),
'Name a held item that heals or protects its holder in battle':'Oran Berry,Sitrus Berry,Lum Berry,Berry Juice,Big Root',
'Name a move whose effect changes with the weather':'Bleakwind Storm,Sandsear Storm,Wildbolt Storm',
'Name a Pokémon that evolves with a Fire, Water, Thunder or Leaf Stone':'Hisuian Voltorb'}
# not in the source, or misspelled there: placed next to the closest item it does list
IT.update({'Dusk Stone':48,'Soft Sand':36,'Fairy Feather':10,'Punching Glove':8,'Covert Cloak':8,'Clear Amulet':6,'Ability Shield':5,'Heavy-Duty Boots':12,'Energy Root':21,'Fossilized Drake':14,'Lumiose Galette':9,'Focus Sash':44})
AB.update({'Lingering Aroma':5,'Quick Feet':30})
KEEP=('villainous team','18 Pokémon types','region from the main','Noble Pokémon','Titan Pokémon')  # no fitting recall data: left alone
G=[p for p in json.load(open('/tmp/fv/G.json')) if p['set'] and not p['data']]
s=open('../../index.html').read()
out={};T='PCTRDS'
for p in G:
    q=p['q']
    if any(k in q for k in KEEP):continue
    # raw answer strings (with their accepted spellings) from the source
    esc=[m for m in re.finditer(r"q:(['\"])(.*?)\1,(?:[^{}]*?)a:(['\"])(.*?)\3\}",s) if m.group(2).replace("\\'","'")==q]
    assert esc,q
    raw={};old=[]
    for seg in esc[0].group(4).replace("\\'","'").split('|'):
        t,l=seg.split(':',1)
        for it in l.split(','):old.append((it,t));raw[it.split('=')[0]]=it
    kind=p['c'];src=[MV] if kind=='move' else [AB] if kind=='ability' else None
    def val(n):
        if 'region from the main' in q:return RG.get(n)
        if kind=='move':return MV.get(n)
        if kind=='ability':return AB.get(n)
        if n in SP and kind!='item':return SP[n]
        if n in BE:return BE[n]*(.72 if 'Berry' not in q else 1)
        return IT.get(n)
    have=[(n.split('=')[0],n,t) for n,t in old]
    for n in filter(None,ADD.get(q,'').split(',')):
        k=n.split('=')[0]
        if k not in raw:have.append((k,n,None))
    mean={}
    for t in T:
        v=[val(k) for k,_,tt in have if tt==t and val(k) is not None]
        if v:mean[t]=sum(v)/len(v)
    allv=[val(k) for k,_,_ in have if val(k) is not None]
    miss=[k for k,_,_ in have if val(k) is None]
    if len(allv)<len(have)*.6:print('!! thin data',q,miss)
    def v(k,t):
        if '(like the '+k in q or '(like '+k in q:return 1e9  # named in the question
        x=val(k)
        return x if x is not None else mean.get(t,min(allv))
    order=sorted(range(len(have)),key=lambda i:(-v(have[i][0],have[i][2]),T.index(have[i][2]) if have[i][2] else 9,i))
    n0=len(old);cnt=[sum(1 for _,t in old if t==x) for x in T]
    cum=0;res={t:[] for t in T};edges=[]
    for c in cnt:cum+=c;edges.append(round(cum/n0*len(have)))
    for pos,i in enumerate(order):
        t=next(T[j] for j in range(6) if pos<edges[j]);res[t].append(have[i][1])
    out[q]='|'.join(t+':'+','.join(res[t]) for t in T if res[t])
    ot={k:t for k,_,t in have};nt={x.split('=')[0]:t for t in T for x in res[t]}
    mv=[k+' '+str(ot[k])+'>'+nt[k] for k in nt if ot[k]!=nt[k] and ot[k]]
    print('\n'+q[5:],len(old),'->',len(have),'moved',len(mv),'| no data:',miss,'\n ',out[q])
json.dump(out,open('hand.json','w'),ensure_ascii=False)
