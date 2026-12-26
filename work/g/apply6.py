P='/home/claude/pokedive/index.html';s=open(P).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
rep("function groupsPuzzle(date){\n",open('bank3.js').read()+"""function groupsPuzzle(date){
  if(date>=GROUPS3_FROM){var n3=GROUPS_BANK3.length;return GROUPS_BANK3[(dayNum(date)-dayNum(GROUPS3_FROM))%n3];}
""")
rep("var Q5I={};for(var q5k in Q5D.ins)","""/* v6 prompts (from DAILY_EPOCH6): anime, game history, features you can see, early-route families and Pokédex
   nicknames. Each is a hand-checked list of Pokédex numbers from work/g/cats.py. */
var DAILY_EPOCH6='2026-12-27',DSCHED6={};
function Q6ON(){return today()>=DAILY_EPOCH6;}
"""+open('q6d.js').read()+"""Q6D.forEach(function(d){
  var S=SET(d[5]),what=d[4].replace(/^Name (a Pokémon |the )/,'').replace(/ \\(.*\\)$/,'');
  dp5(d[0],d[1],d[2],d[3],d[4],function(e){return !!S[e.id];},function(e){return e.name+' isn\\'t on DailyDex\\'s list for "'+what+'".';},{min:6,lg:d[2]+'2'}).v6=true;
});
var Q5I={};for(var q5k in Q5D.ins)""")
rep("inspire:'Inspirations',","inspire:'Inspirations',anime:'Anime',games:'Game history',")
rep("function makeSched5(list,seed){","/* recent (optional): prompts dealt lately, oldest first. They go to the back of the first decks. */\nfunction makeSched5(list,seed,recent){")
rep("  S.n=Math.min(7,S.names.length);\n  return S;","  S.n=Math.min(7,S.names.length);S.recent=recent||[];\n  return S;")
rep("      if(!prev)dk=shuffle(S.groups[g].slice(),rd);\n","      if(!prev){dk=shuffle(S.groups[g].slice(),rd);var rc=S.recent;if(rc.length)dk=dk.filter(function(p){return rc.indexOf(p)<0;}).concat(rc.filter(function(p){return dk.indexOf(p)>=0;}));}\n")
rep("return p.s5===code5&&avail5(p,F);}","return p.s5===code5&&(!p.v6||Q6ON())&&avail5(p,F);}")
rep("return p.s5===code5&&avail5(p,ALLF);}),'pd5|'+diff)};","return p.s5===code5&&!p.v6&&avail5(p,ALLF);}),'pd5|'+diff)};")
rep("  if(date>=DAILY_EPOCH5){\n","""  if(date>=DAILY_EPOCH6){
    /* from Dec 27, 2026: the v6 prompts join in, and anything dealt since Dec 5 waits its turn */
    var code6=diff==='legend'?'L':'N',i6=Math.round((Date.parse(date+'T00:00:00Z')-Date.parse(DAILY_EPOCH6+'T00:00:00Z'))/864e5),s6=DSCHED6[diff];
    if(!s6){
      /* matched by wording, because older sets had their own copies of some prompts */
      var pool6=NORMALP.concat(GAMEP).filter(function(p){return p.s5===code6&&avail5(p,ALLF);}),seen=[];
      for(var k6=21;k6>=0;k6--)dailyPrompts(new Date(Date.parse('2026-12-26T00:00:00Z')-k6*864e5).toISOString().slice(0,10),diff).forEach(function(o){
        pool6.forEach(function(p){if(p.q===o.q||(/always (fe)?male/.test(p.q)&&/always (fe)?male/.test(o.q))){var at=seen.indexOf(p);if(at>=0)seen.splice(at,1);seen.push(p);}});
      });
      s6=DSCHED6[diff]={upTo:-1,days:[],S:makeSched5(pool6,'pd6|'+diff,seen)};
    }
    while(s6.upTo<i6){s6.upTo++;s6.days[s6.upTo]=schedDay5(s6.S);}
    return shuffle(s6.days[i6].slice(),rng('pokedive6|'+diff+'|'+date));
  }
  if(date>=DAILY_EPOCH5){
""")
open(P,'w').write(s);print(len(s))
