import json,sys
sys.path.insert(0,'/home/claude/pokedive/work/q')
from mycol import ALL
L={'R':'red','O':'orange','Y':'yellow','G':'green','B':'blue','P':'purple','K':'pink','N':'brown','X':'black','A':'gray','W':'white'}
M=json.load(open('/tmp/pk/acc.json'))
names=open('/home/claude/pokedive/index.html').read().split('var DEX="')[1].split('"')[0].split('|')
mine={i+1:([L[c] for c in ALL[i]] if ALL[i]!='?' else None) for i in range(1025)}
if __name__=='__main__':
    for n in ['Pikachu','Snorlax','Mewtwo','Umbreon','Tyranitar','Rayquaza','Lucario','Garchomp','Zekrom','Greninja','Mimikyu','Corviknight','Dragapult','Meowscarada','Gholdengo','Pecharunt','Blissey','Deoxys','Arceus','Genesect','Volcanion','Melmetal','Enamorus']:
        i=names.index(n)+1;print(n,mine[i],'| measured',M[str(i)])
    dis=[i for i in range(1,1026) if mine[i] and not set(mine[i])&set(M[str(i)])]
    print('no overlap with measured:',len(dis))
    json.dump(dis,open('/tmp/pk/dis.json','w'))
