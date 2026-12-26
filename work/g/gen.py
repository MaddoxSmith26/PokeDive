import random,json,sys,collections
from cats import *
N=120;GAP=26;START='2026-12-27'
CAT=[c for c in C if c['d']<9];BY={c['n']:c for c in CAT}
for c in CAT:c['all']=c['core']|c['block']
# what ran on the last days of the old bank (day -k), so new puzzles don't bring it straight back
OLD=json.load(open('old.json'))   # {days ago: [names]}
MAP={'Based on dogs or wolves':'Based on dogs or wolves','Based on objects':'Based on everyday objects','Based on turtles':'Based on turtles or tortoises','Based on pigs':'Based on pigs or boars','Based on fish':'Based on fish','Based on sheep, goats or cattle':'Based on sheep, goats or cattle','Evolve by trading':'Come from a trade evolution','Weigh over 500 kg':'Weigh over 400 kg',"Jessie, James or Meowth's Pokémon in the anime":"Jessie's Pokémon in the anime",'Got their evolution in a later generation':'Evolutions added in a later generation than the Pokémon they evolve from','Holding an item in their sprite':'Hold an item in their sprite','Body is just a head (Pokédex shape)':'Body is just a head (official body shape)','Made of more than one body':'Made of more than one body (official body shape)','Names that are palindromes':'Names that are palindromes (same backward)','Names that sound like real words':'Names that sound like a real word','Based on horses':'Based on horses or zebras'}
def gp(d):return 21 if d==1 else GAP
def build(seed):
    rd=random.Random(seed);last={};use=collections.Counter();lp={};out=[];first={}
    famlast={}
    for k,names in OLD.items():
        for n in names:
            m=n.replace('Based on bears','Based on bears or pandas');m=MAP.get(m,m);m=m.replace('Evolve with a Thunder','Come from using a Thunder').replace('Evolve with a Moon','Come from using a Moon')
            if m in BY:last[m]=max(last.get(m,-99),-int(k))
            elif int(k)<5:print('unmapped',m) if seed==1 else None
    for day in range(N):
        ok=None
        for attempt in range(400):
            ch=[];fams=set()
            for d in (4,3,2,1):
                pool=[c for c in CAT if c['d']==d and c['f'] not in fams and day-last.get(c['n'],-99)>=gp(d) and not (c['n'] in first and first[c['n']]+N-day<gp(d))]
                if not pool:break
                w=[(0.12**use[c['n']])*(0.35 if day-famlast.get(c['f'],-9)<2 and d in(2,3) else 1)*(2.2 if c['f'] in('anime','look','games','theme') else 1) for c in pool]
                c=rd.choices(pool,w)[0];ch.append(c);fams.add(c['f'])
            if len(ch)<4:continue
            ch=ch[::-1];grp=[];good=True;seen=set()
            order=sorted(range(4),key=lambda k:len(ch[k]['core']))
            res=[None]*4
            for k in order:
                bad=set().union(*[ch[j]['all'] for j in range(4) if j!=k])
                cand=[i for i in ch[k]['core'] if i not in bad and i not in seen]
                if len(cand)<4:good=False;break
                pick=[];roots=set();cd=6
                small=len({root(i) for i in cand})<4
                def wt_(i):return (0.03+FAME[i])**1.6*(0.08 if day-lp.get(i,-99)<cd else 1)*(0.4 if day-lp.get(i,-99)<20 else 1)
                pool=list(cand)
                while len(pick)<4 and pool:
                    i=rd.choices(pool,[wt_(x) for x in pool])[0];pool.remove(i)
                    if not small and root(i) in roots:continue
                    pick.append(i);roots.add(root(i))
                if len(pick)<4:good=False;break
                if attempt<300 and sum(day-lp.get(i,-99)<cd for i in pick)>0:good=False;break
                res[k]=pick;seen|=set(pick)
            if not good:continue
            ok=(ch,res);break
        if not ok:return None
        ch,res=ok
        for c,g in zip(ch,res):
            last[c['n']]=day;use[c['n']]+=1;first.setdefault(c['n'],day);famlast[c['f']]=day
            for i in g:lp[i]=day
        out.append([[t,c['n'],g] for t,c,g in zip('PGUM',ch,res)])
    return out,use
if __name__=='__main__':
    r=None
    for seed in range(1,400):
        r=build(seed)
        if r:break
    out,use=r;print('seed',seed,'groups used',len(use),'of',len(CAT),'max uses',use.most_common(3))
    # independent check
    prev={};mg=999
    for d,p in enumerate(out*2):
        ids=[i for g in p for i in g[2]];assert len(set(ids))==16
        for g in p:
            for h in p:
                for i in g[2]:assert (i in BY[h[1]]['core'])==(g is h) and (g is h or i not in BY[h[1]]['all']),(p,i)
            if g[1] in prev:mg=min(mg,d-prev[g[1]])
            prev[g[1]]=d
    print('shortest gap (easy groups 21, the rest 26) between the same group',mg)
    wk=[len({BY[g[1]]['f'] for p in out[k:k+7] for g in p}) for k in range(0,N,7)];print('families per week',wk)
    json.dump(out,open('bank3.json','w'),ensure_ascii=False,separators=(',',':'))
    for d,p in enumerate(out[:16]):print(d,' | '.join('%s %s: %s'%(g[0],g[1],', '.join(DEX[i-1] for i in g[2])) for g in p))
