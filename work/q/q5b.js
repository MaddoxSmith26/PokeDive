/* v5 membership: which set and group every prompt belongs to from DAILY_EPOCH5.
   Forms count (p.alts) wherever the question is about types, matchups, stats, size or Abilities. */
function pcount(p,F){var P=poolOf(p,F);return p.altOnly?P.list.length:P.n0;}
(function(){
  var NG={type:'type',dual:'type',matchup:'matchup',region:'region',evo:'evo',letter:'names',size:'size',egg:'egg'};
  NORMALP.concat(GAMEP).forEach(function(p){
    var id=p.id||'';
    if(p.data&&/^(ty|du|wk|sv|rs|im|pu|qw|ab)\d/.test(id)||/^(bh|bt)\d$|^(bs600|bs300|b150|sp20|w500)$|^sz/.test(id))p.alts=true;
    if(p.v5)return;
    var s=set4(p),g=p.g3;
    if(!s)return;
    if(/^(rs|im)\d+$/.test(id)){s='L';g='matchup2';}
    else if(/^(co|sh)\d+$/.test(id)){s='L';g='tags';}
    else if(/^in[a-z]/.test(id))return;
    else if(!p.data&&/real-world place/.test(p.q))return;
    else if(/^tr\d/.test(id)&&pcount(p,ALLF)>=NORMALMIN){s='N';g='typereg';}
    else if(s==='N')g=NG[p.c]||'special';
    p.s5=s;p.g5=g;
  });
})();
/* runs after pools exist: Normal only keeps v5 prompts with NORMALMIN or more answers */
function q5fix(){
  if(q5fix.done)return;q5fix.done=true;
  NORMALP.forEach(function(p){
    if(!p.v5||p.s5!=='N')return;
    var n=ENT.filter(function(e){return !e.form&&p.test(e);}).length;
    if(n<NORMALMIN){p.s5=p.lg===0?null:'L';p.g5=p.lg||'deep';}
  });
}
function avail5(p,F){return available(p,F)&&(p.s5!=='N'||!p.data||pcount(p,F)>=NORMALMIN);}
/* v5 schedule. Every group earns credit each day in proportion to its size (a group of 30 or more earns
   the most), and the seven groups with the most credit each deal one prompt from their own shuffled deck.
   Small groups come up less often, so a prompt takes about a month or longer to return. */
function makeSched5(list,seed){
  var S={seed:seed,groups:{},names:[],credit:{},rate:{},decks:{},cycles:{},last:{},order:{}};
  list.forEach(function(p){var g=p.g5;if(!S.groups[g]){S.groups[g]=[];S.names.push(g);}S.groups[g].push(p);});
  S.names.sort();
  var r=rng(seed+'|init'),c=1,cap=0.6,lo,hi,it;
  /* Rates add up to seven picks a day. A group's rate is its size over 30 (so a prompt takes a month to
     come back), held under a cap so the biggest groups don't show up every single day. With plenty of
     prompts everything slows down together; with too few, the cap is raised first, then the pace. */
  function total(c,cap){var t=0;S.names.forEach(function(g){t+=Math.min(cap,c*S.groups[g].length/30);});return t;}
  if(total(1,0.6)>=7){lo=0;hi=1;for(it=0;it<50;it++){c=(lo+hi)/2;if(total(c,cap)<7)lo=c;else hi=c;}}
  else if(total(1,1)>=7){lo=0.6;hi=1;for(it=0;it<50;it++){cap=(lo+hi)/2;if(total(c,cap)<7)lo=cap;else hi=cap;}}
  else{cap=1;lo=1;hi=40;for(it=0;it<50;it++){c=(lo+hi)/2;if(total(c,cap)<7)lo=c;else hi=c;}}
  S.names.forEach(function(g){S.rate[g]=Math.min(cap,c*S.groups[g].length/30);S.credit[g]=r();});
  S.n=Math.min(7,S.names.length);
  return S;
}
function schedDay5(S){
  S.names.forEach(function(g){S.credit[g]+=S.rate[g];});
  var order=S.names.slice().sort(function(a,b){return S.credit[b]-S.credit[a]||(a<b?-1:1);}).slice(0,S.n);
  return order.map(function(g){
    S.credit[g]-=1;
    var dk=S.decks[g];
    if(!dk||!dk.length){
      /* the first round is a full shuffle; later rounds only shuffle inside small blocks of the last
         order, so a prompt never comes back until nearly every other prompt in its group has had a turn */
      var c=S.cycles[g]=(S.cycles[g]||0)+1,prev=S.order[g],rd=rng(S.seed+'|'+g+'|'+c);
      if(!prev)dk=shuffle(S.groups[g].slice(),rd);
      else{dk=[];for(var b=Math.max(2,Math.ceil(prev.length/12)),i=0;i<prev.length;i+=b)dk=dk.concat(shuffle(prev.slice(i,i+b),rd));}
      S.order[g]=dk.slice();S.decks[g]=dk;
    }
    var p=dk.shift();S.last[g]=p;return p;
  });
}
