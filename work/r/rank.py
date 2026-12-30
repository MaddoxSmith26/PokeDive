# species order from Dec 31: 65% recall (JetPunk "All The Pokemon (No Types)", 118k plays), 35% popularity
# (2019 r/pokemon favourite survey, 52,725 votes, Gens 1-7, averaged with the older popularity order; older order alone for Gens 8-9)
import re,csv,json
s=open('/tmp/index.pre8.html').read()
D=re.search(r'DEX="([^"]+)"',s).group(1).split('|');f=re.search(r'"?fame"?:"([0-9a-f]+)"',s).group(1)
old=[1-(int(f[i*3:i*3+3],16)-1)/1024 for i in range(1025)]
R={}
for g in open('recall.txt').read().replace('\n',' ').split(';'):
    if not g.strip():continue
    p,ns=g.strip().split(': ',1)
    for n in ns.split(','):
        n=n.strip();assert n not in R,n;R[n]=int(p)
bad=[n for n in R if n not in D];miss=[n for n in D if n not in R]
print(len(R),'unknown',bad,'missing',miss)
def pct(v):  # average-rank percentile, ties shared
    k=[x for x in v if x is not None];srt=sorted(k)
    from bisect import bisect_left as l,bisect_right as r
    return [None if x is None else (l(srt,x)+r(srt,x)-1)/2/(len(srt)-1) for x in v]
votes={int(r['']):float(r['votes']) for r in csv.DictReader(open('/tmp/fv/r/data/df_ranked.csv'))}
assert all(D[i-1]==n for i,n in ((1,'Bulbasaur'),(734,'Yungoos')))
rc=pct([R.get(n) for n in D]);vt=pct([votes.get(i+1) for i in range(1025)])
pop=[(old[i]+vt[i])/2 if vt[i] is not None else old[i] for i in range(1025)]
sc=[.65*(rc[i] if rc[i] is not None else 0)+.35*pop[i] for i in range(1025)]
o=sorted(range(1025),key=lambda i:(-sc[i],i));rank=[0]*1025
for k,i in enumerate(o):rank[i]=k+1
if __name__=='__main__':
    print([D[i] for i in o[:80]]);print([D[i] for i in o[-50:]])
    ch=sorted(range(1025),key=lambda i:rank[i]-(1+1024*(1-old[i])))
    print('now more common:',[D[i] for i in ch[:40]]);print('now rarer:',[D[i] for i in ch[-40:]])
