import json,collections,math
P=json.load(open('/tmp/pk/pal.json'))
names=open('/home/claude/pokedive/index.html').read().split('var DEX="')[1].split('"')[0].split('|')
def lab(r,g,b):
    def f(c):
        c/=255;return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
    r,g,b=f(r),f(g),f(b)
    x=(r*0.4124+g*0.3576+b*0.1805)/0.95047;y=r*0.2126+g*0.7152+b*0.0722;z=(r*0.0193+g*0.1192+b*0.9505)/1.08883
    g2=lambda t:t**(1/3) if t>0.008856 else 7.787*t+16/116
    x,y,z=g2(x),g2(y),g2(z);return (116*y-16,500*(x-y),200*(y-z))
SW={'red':['#d82020','#b01818','#e84838','#f06050','#8c1414','#f04830','#e83828','#c83028'],'orange':['#f08030','#e86018','#f8a040','#d06820','#f09048','#f8a830','#e89028','#f8b048','#e07830','#f89850'],
 'yellow':['#f8d030','#f8e060','#e8b820','#fff080','#d8a818'],'green':['#40a840','#78c850','#207830','#a0d870','#508848','#305c30','#90b060'],
 'blue':['#3878e8','#6890f0','#2850a0','#58b8e8','#88c8f0','#1c3878','#4898b8','#70a8c0','#305870'],
 'teal':['#30a898','#58c8b8','#208070','#407c78','#68a8a0'],
 'purple':['#8848b8','#a868d0','#603088','#7858a8','#503068','#b890d8','#684878'],'pink':['#f890b0','#f8b8c8','#e86090','#f070a0','#f8c8d8','#d86888','#e8a0b0'],
 'brown':['#885830','#a87040','#603818','#c09060','#785038','#b88858','#d0a878','#503420','#987858'],
 'black':['#181818','#282830','#303030','#201828','#383840'],'gray':['#888888','#a8a8a8','#686868','#787888','#9898a8','#585860','#b8b8c0'],
 'white':['#f8f8f8','#e8e8e8','#f8f0d8','#f0e8c8','#e0e0e8','#f8f8e0','#d8d8d8']}
SWL=[(k,lab(int(h[1:3],16),int(h[3:5],16),int(h[5:7],16))) for k,v in SW.items() for h in v]
cache={}
def name(k):
    if k in cache:return cache[k]
    r,g,b=((k>>10)&31)*8+4,((k>>5)&31)*8+4,(k&31)*8+4;L=lab(r,g,b);best=min(SWL,key=lambda s:(s[1][0]-L[0])**2*0.6+(s[1][1]-L[1])**2+(s[1][2]-L[2])**2)[0]
    cache[k]=best;return best
def shares(i):
    c=collections.Counter()
    for k,n in P[str(i)]:c[name(k)]+=n
    return c
def acc(i):
    c=shares(i);n=sum(c.values());blk=c['black'];rest=max(1,n-blk)
    sh={k:c[k]/rest for k in c if k!='black'}
    if not sh:return ['black']
    top=max(sh,key=sh.get)
    out=[k for k,x in sorted(sh.items(),key=lambda t:-t[1]) if x>=0.25]
    out=[k for k in out if not(k in('white','gray') and sh[k]<0.4 and k!=top)]
    out=[k for k in out if not(blk/n>=0.5 and c[k]/n<0.15)]
    if sh.get('white',0)>=0.2 and sh.get('white',0)+sh.get('gray',0)>=0.6 and 'white' not in out:out.append('white')
    if blk/n>=0.5:out.insert(0,'black')
    elif blk/n>=0.38:out.append('black')
    if not out:out=[top]
    # teal reads as both blue and green
    o2=[]
    for k in out:
        for x in (['blue','green'] if k=='teal' else [k]):
            if x not in o2:o2.append(x)
    return o2
A={i:acc(i) for i in range(1,1026)}
json.dump(A,open('/tmp/pk/acc.json','w'))
if __name__=='__main__':
    for n in ['Charizard','Dragonite','Snorlax','Mewtwo','Arcanine','Gengar','Lucario','Machamp','Umbreon','Pidgey','Diglett','Staryu','Slowpoke','Alakazam','Butterfree','Bulbasaur','Clefairy','Absol','Zekrom','Jigglypuff','Muk','Vileplume','Mew','Magikarp','Ho-Oh','Blaziken','Psyduck','Tyranitar','Eevee','Vulpix','Growlithe','Charmander','Raichu','Darkrai','Houndoom','Luxray','Garchomp','Pikachu','Squirtle','Gyarados','Espeon','Sylveon','Lugia','Reshiram','Metagross','Ditto','Wooper','Greninja','Mimikyu','Rayquaza','Scizor','Lapras','Kyogre','Groudon','Onix','Electabuzz','Voltorb','Kangaskhan']:
        i=names.index(n)+1;print(n,A[i],end=' | ')
    print();print(collections.Counter(len(v) for v in A.values()),collections.Counter(x for v in A.values() for x in v))
