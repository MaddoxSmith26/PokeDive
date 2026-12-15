import re,sys
P=sys.argv[1] if len(sys.argv)>1 else '/home/claude/pokedive/index.html'
s=open(P).read()
def rep(a,b,n=1):
    global s
    if s.count(a)!=n:sys.exit('count %d for %r'%(s.count(a),a[:70]))
    s=s.replace(a,b)
q5d=open('q5d.js').read();q5=open('q5.js').read();q5b=open('q5b.js').read()
rep("/* ---------- pools, filters and tiers ---------- */",q5d+"\n"+q5+"\n/* ---------- pools, filters and tiers ---------- */")
rep("function xs(e){return e.id-1;}","function xs(e){return e.alt?e.xi:e.id-1;}")
rep("  if(FMAP[n])return FMAP[n];\n","  if(FMAP[n])return FMAP[n];\n  if(AMAP[n]&&Q5ON())return p&&p.alts?AMAP[n]:AMAP[n].base;\n")
rep("  var id=p.id,i=e.id-1,m;\n","  var id=p.id,i=e.id-1,m;\n  if(e.alt)return false;\n")
rep("""  var surp=today()>=SURPON,key=p.id+'|'+fkey(F)+(surp?'|s':'');
  if(PCACHE[key])return PCACHE[key];
  var list=ENT.filter(function(e){
    if(e.form&&!p.forms)return false;
    if(!p.test(e))return false;
    return p.gimmick!==undefined||F[e.reg];
  });
""","""  var surp=today()>=SURPON,q5=!!p.alts&&Q5ON(),key=p.id+'|'+fkey(F)+(surp?'|s':'')+(q5?'|5':'');
  if(PCACHE[key])return PCACHE[key];
  var list=ENT.filter(function(e){
    if(e.form&&!p.forms)return false;
    if(!p.test(e))return false;
    return p.gimmick!==undefined||F[e.reg];
  }),n0=list.length;
  if(q5)list=list.concat(ALT.filter(function(e){return p.test(e)&&(p.gimmick!==undefined||F[e.reg]);}));
""")
rep("""  return PCACHE[key]={list:list,map:map,lifted:lifted};""","""  /* v5: a plain species name counts through one of its forms, one tier more common than that form */
  var broad={};
  if(q5){
    var UP={S:'D',D:'R',R:'T',T:'P',P:'P',C:'P'},RK={S:0,D:1,R:2,T:3,P:4};
    list.forEach(function(e){
      if(!e.alt&&!e.form)return;
      var b='s'+e.id;if(map[b])return;
      var t=UP[map[e.k]];
      if(!broad[b]||RK[t]<RK[broad[b].t])broad[b]={t:t,via:e.name};
    });
  }
  return PCACHE[key]={list:list,map:map,lifted:lifted,n0:n0,broad:broad};""")
rep("    return poolOf(p,F).list.length>=(p.min||5);","    return pcount(p,F)>=(p.min||5);")
rep("function avail3(p,F){return available(p,F)&&(p.set3!=='N'||!p.data||poolOf(p,F).list.length>=NORMALMIN);}","function avail3(p,F){return available(p,F)&&(p.set3!=='N'||!p.data||pcount(p,F)>=NORMALMIN);}\n"+q5b+"q5fix();")
rep("if(poolOf(p,ALLF).list.length>=40)N(p,'names');","if(pcount(p,ALLF)>=40)N(p,'names');")
rep("    if(p.set3!=='N'||poolOf(p,ALLF).list.length>=NORMALMIN)return;","    if(p.set3!=='N'||pcount(p,ALLF)>=NORMALMIN)return;")
rep("""    if(t)return {ok:true,a:e.name,t:t,id:e.id,gem:!!(P.lifted&&P.lifted[e.k])};
""","""    if(t)return {ok:true,a:e.name,t:t,id:e.id,gem:!!(P.lifted&&P.lifted[e.k])};
    if(P.broad&&P.broad[e.k])return {ok:true,a:e.name,t:P.broad[e.k].t,id:e.id,via:P.broad[e.k].via};
""")
rep("if(j&&j.ok){var sr={a:j.a,t:j.t,p:TIERS[j.t].p,id:j.id};if(j.gem)sr.gem=1;","if(j&&j.ok){var sr={a:j.a,t:j.t,p:TIERS[j.t].p,id:j.id};if(j.gem)sr.gem=1;if(j.via)sr.via=j.via;")
rep("  if(r.gem)rv.appendChild(el('div','gem','HIDDEN GEM! Most players never think of this one.'));","  if(r.gem)rv.appendChild(el('div','gem','HIDDEN GEM! Most players never think of this one.'));\n  if(r.via)rv.appendChild(el('div','via','Counts through '+r.via+'. Name the exact form to score higher.'));")
rep("var g=merged==='g3'?p.g3:merged?dgrp(p):p.c;","var g=merged==='g5'?p.g5:merged==='g3'?p.g3:merged?dgrp(p):p.c;")
rep("""  if(!legacy){
    var code=diff==='legend'?'L':'N',""","""  if(!legacy&&Q5ON()){
    var code5=diff==='legend'?'L':'N',own5=NORMALP.concat(GAMEP).filter(function(p){return p.s5===code5&&avail5(p,F);});
    return shuffle(pickCats(own5,7,rand,'g5'),rand);
  }
  if(!legacy){
    var code=diff==='legend'?'L':'N',""")
rep("""  if(date>=DAILY_EPOCH4){""","""  if(date>=DAILY_EPOCH5){
    /* from Dec 16, 2026: the reworked question sets (see the v5 notes above) */
    var code5=diff==='legend'?'L':'N',i5=Math.round((Date.parse(date+'T00:00:00Z')-Date.parse(DAILY_EPOCH5+'T00:00:00Z'))/864e5),s5=DSCHED5[diff];
    if(!s5)s5=DSCHED5[diff]={upTo:-1,days:[],S:makeSched5(NORMALP.concat(GAMEP).filter(function(p){return p.s5===code5&&avail5(p,ALLF);}),'pd5|'+diff)};
    while(s5.upTo<i5){s5.upTo++;s5.days[s5.upTo]=schedDay5(s5.S);}
    return shuffle(s5.days[i5].slice(),rng('pokedive5|'+diff+'|'+date));
  }
  if(date>=DAILY_EPOCH4){""")
rep("  if(p.pk)ENT.forEach(function(e){if(e.form)m[norm(e.name)]=e.name;});","  if(p.pk)ENT.forEach(function(e){if(e.form)m[norm(e.name)]=e.name;});\n  if(p.pk&&Q5ON())ALT.forEach(function(e){m[norm(e.name)]=e.name;});")
rep(".reveal .gem{margin-top:8px;font-family:var(--display);font-size:8px;line-height:1.6;color:#ffe27a}",".reveal .gem{margin-top:8px;font-family:var(--display);font-size:8px;line-height:1.6;color:#ffe27a}\n.reveal .via{margin-top:8px;font-size:12px;line-height:1.4;opacity:.85}")
rep("form:'Regional forms',letter:'Letters',","form:'Regional forms',letter:'Letters',look:'Looks',stage:'Evolution stage',forms:'Forms',unique:'One of a kind',")
rep("Wrong answers bounce back, so keep guessing until time runs out.</p>","Wrong answers bounce back, so keep guessing until time runs out.</p><p>Forms count when the question is about types, matchups, stats, size or Abilities. Naming the exact form, like Mega Charizard X or Wash Rotom, scores on that form&#39;s own rarity. The plain name still counts when only a form fits, one tier more common.</p><p>On Normal, colors and body shapes go by how a Pokémon looks. The official Pokédex color and shape tags are Legendary questions.</p>")
open(P,'w').write(s)
print('applied',len(s))
