import json,collections
C=json.load(open('/tmp/pk/col.json'));N=['red','orange','yellow','green','blue','purple','pink','brown','black','gray','white']
names=open('/home/claude/pokedive/index.html').read().split('var DEX="')[1].split('"')[0].split('|')
def acc(v):
    n=v[0];c=v[1:];blk=c[8];rest=n-blk
    sh={N[i]:c[i]/max(1,rest) for i in range(11) if i!=8}
    top=max(sh,key=sh.get)
    out=[k for k,x in sorted(sh.items(),key=lambda t:-t[1]) if x>=0.24]
    out=[k for k in out if not(k in('white','gray') and sh[k]<0.38 and k!=top)]
    if blk/n>=0.5:out.insert(0,'black')
    elif blk/n>=0.4:out.append('black')
    if not out:out=[top]
    return out
A={i:acc(C[str(i)]) for i in range(1,1026)}
json.dump(A,open('/tmp/pk/acc.json','w'))
if __name__=='__main__':
    for n in ['Charizard','Dragonite','Snorlax','Mewtwo','Arcanine','Gengar','Lucario','Machamp','Umbreon','Pidgey','Diglett','Staryu','Slowpoke','Alakazam','Butterfree','Bulbasaur','Clefairy','Absol','Zekrom','Jigglypuff','Muk','Vileplume','Mew','Magikarp','Ho-Oh','Blaziken','Psyduck','Tyranitar','Snorlax','Eevee','Vulpix','Growlithe','Charmander','Raichu','Darkrai','Houndoom','Luxray','Garchomp']:
        i=names.index(n)+1;print(n,A[i],end=' | ')
    print();print(collections.Counter(len(v) for v in A.values()),collections.Counter(x for v in A.values() for x in v))
