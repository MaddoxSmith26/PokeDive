P='/home/claude/pokedive/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
# ---- spelling help
i=s.index("function suggest(p,raw){");j=s.index("\n}\n",i)+3
s=s[:i]+"""/* Spelling help for dives and raids. A guess is compared with every name two ways, letter by letter (swapped
   neighbors count as one slip) and by sound, and a long enough beginning of a name counts too. */
function slips(a,b,max){
  var la=a.length,lb=b.length,p2=null,p1=[],cur,i,j;
  if(Math.abs(la-lb)>max)return max+1;
  for(j=0;j<=lb;j++)p1[j]=j;
  for(i=1;i<=la;i++){
    cur=[i];var low=i;
    for(j=1;j<=lb;j++){
      var v=Math.min(p1[j]+1,cur[j-1]+1,p1[j-1]+(a[i-1]===b[j-1]?0:1));
      if(p2&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])v=Math.min(v,p2[j-2]+1);
      cur[j]=v;if(v<low)low=v;
    }
    if(low>max)return max+1;
    p2=p1;p1=cur;
  }
  return p1[lb];
}
function soundOf(n){
  return n.replace(/ph/g,'f').replace(/tch/g,'ch').replace(/ch/g,'C').replace(/sh|sch/g,'S').replace(/th/g,'t').replace(/gh/g,'g').replace(/wh/g,'w').replace(/rh/g,'r')
    .replace(/ck/g,'k').replace(/qu?/g,'kw').replace(/x/g,'ks').replace(/c(?=[eiy])/g,'s').replace(/c/g,'k').replace(/z/g,'s').replace(/dg/g,'j').replace(/^kn/,'n').replace(/^gn/,'n')
    .replace(/ee|ea|ie|ei|ey|y/g,'i').replace(/ai|ay|ae|eigh/g,'a').replace(/oo|ou|ew|ue|eu|ui/g,'u').replace(/oa|ow|oe|au|aw/g,'o').replace(/([a-z])h/g,'$1').replace(/e$/,'').replace(/(.)\\1+/g,'$1');
}
var SOUND={};
function nearNames(qs,keys){
  var out=[],n=qs[0];
  qs=qs.map(function(q){return [q,soundOf(q)];});
  keys.forEach(function(k){
    var L=k.length,max=L<=4?1:L<=6?2:L<=8?3:4,ks=SOUND[k]||(SOUND[k]=soundOf(k)),best=99;
    qs.forEach(function(q){
      var lim=Math.min(max,Math.max(1,Math.ceil(q[0].length*0.4))),a=slips(q[0],k,lim),smax=Math.min(lim,Math.max(1,Math.floor(ks.length/3))),b=slips(q[1],ks,smax);
      if(a>lim&&b>smax)return;
      a=Math.min(a,lim+1);b=Math.min(b,smax+1);
      var c=Math.min(a,(a+b*2)/3+0.1);
      if(q[0].charAt(0)!==k.charAt(0)&&q[1].charAt(0)!==ks.charAt(0))c+=0.6;
      if(c<best)best=c;
    });
    if(n.length>=5&&n.length>=L*0.5&&k.indexOf(n)===0)best=Math.min(best,0.8);   /* typed the start of a longer name */
    if(best<99)out.push([best+Math.abs(L-n.length)*0.02,k]);
  });
  out.sort(function(x,y){return x[0]-y[0]||(x[1]<y[1]?-1:1);});
  if(!out.length)return [];
  var top=out[0][0];
  return out.filter(function(x){return x[0]<=top+(top<=1.2?0.45:0.8);}).slice(0,3).map(function(x){return x[1];});
}
function suggest(p,raw){
  var n=norm(raw);if(n.length<3)return null;
  var pool=poolFor(p),f=forms(p,n),i;
  if(n==='nidoran')return null;
  for(i=0;i<f.length;i++){if(pool[f[i]]||(p.map&&p.map[f[i]]))return null;}
  var found=nearNames(f,Object.keys(pool)).map(function(k){return pool[k];}).filter(function(x,i,a){return a.indexOf(x)===i;});
  return found.length?found:null;
}
"""+s[j:]
i=s.index("function raidNear(n){");j=s.index("\n}\n",i)+3
s=s[:i]+"function raidNear(n){return nearNames([n],Object.keys(RAIDNORM)).map(function(k){return RAIDNORM[k];});}\n"+s[j:]
# ---- v7 sets
rep("var Q5I={};for(var q5k in Q5D.ins)","""/* v7 (from DAILY_EPOCH7): name-length questions retired, the hardest Normal ones moved to Legendary, and sheep and
   cows moved to Normal. [set, group]; '' retires a prompt. Earlier days keep their own sets. */
var DAILY_EPOCH7='2026-12-30',DSCHED7={},Q7MOVE={v613:['L','inspire2'],v612:['L','games2'],v6hor:['L','anime2'],bosheep:['N','inspire']};
[1,2,3,4,5,7,8].forEach(function(n){Q7MOVE['eg'+n]=['L','dex'];});
function set7(p){return /^nl\\d+$/.test(p.id||'')?'':Q7MOVE[p.id]?Q7MOVE[p.id][0]:p.s5;}
function group7(p){return Q7MOVE[p.id]?Q7MOVE[p.id][1]:p.g5;}
function avail7(p,F){return available(p,F)&&(set7(p)!=='N'||!p.data||!!Q7MOVE[p.id]||pcount(p,F)>=NORMALMIN);}
function Q7ON(){return today()>=DAILY_EPOCH7;}
var Q5I={};for(var q5k in Q5D.ins)""")
rep("function makeSched5(list,seed,recent){","function makeSched5(list,seed,recent,groupOf){")
rep("  list.forEach(function(p){var g=p.g5;if(!S.groups[g])","  list.forEach(function(p){var g=groupOf?groupOf(p):p.g5;if(!S.groups[g])")
rep("var g=merged==='g5'?p.g5:","var g=merged==='g7'?group7(p):merged==='g5'?p.g5:")
rep("  if(!legacy&&Q5ON()){\n","""  if(!legacy&&Q7ON()){
    var code7=diff==='legend'?'L':'N',own7=NORMALP.concat(GAMEP).filter(function(p){return set7(p)===code7&&avail7(p,F);});
    return shuffle(pickCats(own7,7,rand,'g7'),rand);
  }
  if(!legacy&&Q5ON()){
""")
rep("  if(date>=DAILY_EPOCH6){\n","""  if(date>=DAILY_EPOCH7){
    var code7=diff==='legend'?'L':'N',i7=Math.round((Date.parse(date+'T00:00:00Z')-Date.parse(DAILY_EPOCH7+'T00:00:00Z'))/864e5),s7=DSCHED7[diff];
    if(!s7){
      /* anything dealt in the last 25 days, in either mode, waits its turn */
      var pool7=NORMALP.concat(GAMEP).filter(function(p){return set7(p)===code7&&avail7(p,ALLF);}),seen7=[];
      for(var k7=24;k7>=0;k7--)['normal','legend'].forEach(function(m){
        dailyPrompts(new Date(Date.parse('2026-12-29T00:00:00Z')-k7*864e5).toISOString().slice(0,10),m).forEach(function(o){
          pool7.forEach(function(p){if(p.q===o.q){var at=seen7.indexOf(p);if(at>=0)seen7.splice(at,1);seen7.push(p);}});
        });
      });
      s7=DSCHED7[diff]={upTo:-1,days:[],S:makeSched5(pool7,'pd7|'+diff,seen7,group7)};
    }
    while(s7.upTo<i7){s7.upTo++;s7.days[s7.upTo]=schedDay5(s7.S);}
    return shuffle(s7.days[i7].slice(),rng('pokedive7|'+diff+'|'+date));
  }
  if(date>=DAILY_EPOCH6){
""")
open(P,'w').write(s)
