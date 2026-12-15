/* ---------- v5 prompts (from DAILY_EPOCH5) ----------
   Alternate forms (Megas, Primals, Rotom forms and so on) can be answers where the question is about
   types, stats, size or Abilities. Naming the exact form scores on its own rarity; the plain species
   name still counts through that form, one tier more common. Normal uses look-based colors and body
   shapes; the official Pokédex tags are Legendary. Q5D holds the data behind all of it. */
var DAILY_EPOCH5='2026-12-16',DSCHED5={};
function Q5ON(){return today()>=DAILY_EPOCH5;}
var ALT=[],AMAP={},ALTOF={};
Q5D.alt.forEach(function(a,i){
  var b=SPE[a[1]],types=[];for(var j=0;j<a[2].length;j++)types.push(a[2].charCodeAt(j)-97);
  var e={k:'a'+i,id:a[1],name:a[0],alt:true,kind:a[7],types:types,reg:b.reg,col:b.col,stage:b.stage,baby:false,leg:b.leg,myth:b.myth,evolves:b.evolves,fame:b.fame*0.6,base:b,xi:1025+i};
  ALT.push(e);(ALTOF[e.id]=ALTOF[e.id]||[]).push(e);
  a[8].forEach(function(w){if(!DEXMAP[w]&&!FMAP[w])AMAP[w]=e;});
  XD.st[e.xi]=a[3];XD.ab[e.xi]=a[4];XD.ht[e.xi]=a[5];XD.wt[e.xi]=a[6];
});
function dp5(id,set,g,c,q,test,why,x){var p=dp(id,c,q,test,why,x);p.v3=true;p.v5=true;p.s5=set;p.g5=g;return p;}
function sameTypes(a,b){return a.length===b.length&&a.every(function(t){return b.indexOf(t)>=0;});}
function preOf(e){var f=XD.fr[e.id-1];return f?SPE[f]:null;}
function rootOf(e){var p;while((p=preOf(e)))e=p;return e.id;}
/* NORMAL: colors by how the Pokémon looks */
var LOOKC=Q5D.look.split('.'),LCK='ROYGBPKNXAW',LCN=['red','orange','yellow','green','blue','purple','pink','brown','black','gray','white'];
function lookNames(e){return LOOKC[e.id-1].split('').map(function(c){return LCN[LCK.indexOf(c)];}).join(' and ');}
LCN.forEach(function(c,ci){
  dp5('lc'+ci,'N','look','look','Name a Pokémon that\'s mostly '+c+' (going by how it looks)',function(e){return LOOKC[e.id-1].indexOf(LCK.charAt(ci))>=0;},function(e){return e.name+' looks mostly '+lookNames(e)+'.';});
});
/* NORMAL: body shapes by how the Pokémon looks */
var Q5S={};['wing','snake','two7','nolimb'].forEach(function(k){Q5S[k]=SET(Q5D[k]);});
var LSHAPE=[
  ['that walks on four legs',function(e,s){return s===8||e.id===376;}],
  ['that stands on two legs',function(e,s){return s===6||s===12||!!Q5S.two7[e.id];}],
  ['with wings',function(e,s){return s===9||s===13||!!Q5S.wing[e.id];}],
  ['with a long, snake-like body',function(e,s){return !!Q5S.snake[e.id];}],
  ['shaped like a fish',function(e,s){return s===3;}],
  ['with no arms or legs (just a head or a blob)',function(e,s){return s===1||s===5||!!Q5S.nolimb[e.id];}],
  ['shaped like a bug, spider or crab',function(e,s){return s===14||(s===13&&e.types.indexOf(6)>=0);}]];
LSHAPE.forEach(function(x,i){
  dp5('ls'+i,'N','look','look','Name a Pokémon '+x[0],function(e){return x[1](e,XD.shape[e.id-1]);},function(e){return e.name+' isn\'t on DailyDex\'s list of Pokémon '+x[0].replace(/ \(.*\)$/,'')+'.';});
});
/* NORMAL: color and shape together (only pairs with plenty of answers are kept) */
LCN.forEach(function(c,ci){LSHAPE.forEach(function(x,si){
  dp5('lx'+ci+'_'+si,'N','look2','look','Name a mostly '+c+' Pokémon '+x[0],function(e){return LOOKC[e.id-1].indexOf(LCK.charAt(ci))>=0&&x[1](e,XD.shape[e.id-1]);},function(e){return LOOKC[e.id-1].indexOf(LCK.charAt(ci))<0?e.name+' looks mostly '+lookNames(e)+'.':e.name+' isn\'t on DailyDex\'s list of Pokémon '+x[0].replace(/ \(.*\)$/,'')+'.';},{lg:0});
});});
/* based on: big lists are Normal, narrow ones are Legendary */
var Q5I={};for(var q5k in Q5D.ins)Q5I[q5k]=SET(Q5D.ins[q5k]);
[['cat','a cat (big cats count)'],['dog','a dog or wolf'],['monkey','a monkey or ape'],['rodent','a mouse, rat, squirrel or other rodent'],
 ['fish','a fish (seahorses and rays count)'],['bird','a bird'],['food','a food, fruit or drink'],['object','an object, like a magnet, key, candle or sword'],
 ['dino','a dinosaur or other prehistoric creature'],['plant','a plant, flower, tree or mushroom'],['sea','a sea creature that isn\'t a fish, like a crab, jellyfish, seal or whale'],
 ['moth','a butterfly, moth or caterpillar'],['lizard','a lizard, chameleon or salamander'],['weapon','a weapon, or one that carries one, like a sword, hammer or cannon'],
 ['flower','a flower'],['space','the sun, moon, stars or outer space'],['gem','a rock, crystal or gemstone'],['machine','a machine, robot or vehicle'],
 ['fox','a fox'],['bear','a bear or panda'],['rabbit','a rabbit'],['horse','a horse, pony or zebra'],['pig','a pig or boar'],['sheep','a sheep, goat, cow or bull'],
 ['frog','a frog, toad or tadpole'],['turtle','a turtle or tortoise'],['snake','a snake'],['deer','a deer'],['bat','a bat'],['spider','a spider or scorpion'],
 ['beetle','a beetle, ladybug or firefly'],['crab','a crab, lobster or crayfish'],['squid','a squid, octopus or jellyfish'],['whale','a whale, dolphin, seal or sea lion'],
 ['croc','a crocodile or alligator'],['elephant','an elephant, rhino, hippo or mammoth'],['toy','a toy, doll or puppet'],['mushroom','a mushroom'],['tree','a tree']
].forEach(function(x){
  var k=x[0],plain=x[1].replace(/ \(.*\)$/,'').replace(/, like .*$/,'').replace(/, or one that carries one/,'');
  dp5('bo'+k,'N','inspire','inspire','Name a Pokémon based on '+x[1],function(e){return !!Q5I[k][e.id];},function(e){return e.name+' isn\'t on DailyDex\'s list of Pokémon based on '+plain+'.';},{min:6,lg:'inspire2'});
});
/* evolution methods: one broad question on Normal, the specifics on Legendary. Both sides of the evolution count. */
var EVOM=Q5D.evo.split('.');
function evoHas(e,L){return EVOM[e.id-1].indexOf(L)>=0;}
dp5('evm','N','evo','evo','Name a Pokémon whose evolution takes more than leveling up, like a stone, a trade or friendship (both sides count, like Pikachu and Raichu)',function(e){return /[STFDHMO]/.test(EVOM[e.id-1]);},function(e){return !e.evolves&&e.stage===1?e.name+' doesn\'t evolve.':e.name+'\'s evolutions only need leveling up.';});
[['S','that uses an Evolution Stone or another item, like Pikachu and Raichu'],['T','that happens by trading, like Haunter and Gengar'],['F','that needs high friendship, like Golbat and Crobat'],
 ['D','that only happens at a certain time of day, like Eevee and Umbreon'],['H','that needs a held item, like Onix and Steelix'],['M','that needs the Pokémon to know a certain move, like Piloswine and Mamoswine']
].forEach(function(x){
  dp5('ev'+x[0],'L','evo5','evo','Name a Pokémon on either side of an evolution '+x[1],function(e){return evoHas(e,x[0]);},function(e){return !e.evolves&&e.stage===1?e.name+' doesn\'t evolve.':e.name+' isn\'t part of an evolution like that.';},{min:6});
});
/* evolution families */
dp5('e2t','N','evo','evo','Name a Pokémon that gained a second type when it evolved (like Charizard)',function(e){var f=preOf(e);return !!f&&f.types.length===1&&e.types.length===2&&e.types.indexOf(f.types[0])>=0;},function(e){var f=preOf(e);return !f?e.name+' doesn\'t evolve from anything.':e.name+' is '+typeList(e)+' and '+f.name+' is '+typeList(f)+'.';});
dp5('eks','N','evo','evo','Name an evolved Pokémon with exactly the same typing as the Pokémon it evolved from',function(e){var f=preOf(e);return !!f&&sameTypes(e.types,f.types);},function(e){var f=preOf(e);return !f?e.name+' doesn\'t evolve from anything.':e.name+' is '+typeList(e)+' and '+f.name+' is '+typeList(f)+'.';});
dp5('esw','L','evo5','evo','Name a Pokémon that lost or swapped a type when it evolved (just gaining a second type doesn\'t count)',function(e){var f=preOf(e);return !!f&&!f.types.every(function(t){return e.types.indexOf(t)>=0;});},function(e){var f=preOf(e);return !f?e.name+' doesn\'t evolve from anything.':e.name+' kept every type '+f.name+' had.';},{min:6});
var TRI={};SPE.forEach(function(c){if(!c)return;var b=preOf(c),a=b&&preOf(b);if(!a)return;var s=sameTypes(a.types,b.types)&&sameTypes(b.types,c.types),d=!sameTypes(a.types,b.types)&&!sameTypes(b.types,c.types)&&!sameTypes(a.types,c.types);[a,b,c].forEach(function(e){if(s)TRI[e.id]=1;});});
dp5('e3s','N','evo','evo','Name a Pokémon from a three-stage line where all three stages share the same typing (like Machop, Machoke or Machamp)',function(e){return TRI[e.id]===1;},function(e){return e.name+' isn\'t in a three-stage line that keeps one typing all the way through.';});
/* type by stage and region by stage */
function fullEvo(e){return e.stage>=2&&!e.evolves;}
TYPEKEYS.forEach(function(t,ti){
  var T=TYPENAMES[ti];
  dp5('tf'+ti,'N','stage','stage','Name a fully evolved '+T+'-type Pokémon (it must have evolved at least once)',function(e){return fullEvo(e)&&e.types.indexOf(ti)>=0;},function(e){return e.types.indexOf(ti)<0?e.name+' isn\'t '+an(T)+' type.':e.evolves?e.name+' can still evolve.':e.name+' never evolved from anything.';},{min:6,lg:'stage2'});
  dp5('te'+ti,'N','stage','stage','Name '+an(T)+'-type Pokémon that can still evolve',function(e){return e.evolves&&e.types.indexOf(ti)>=0;},function(e){return e.types.indexOf(ti)<0?e.name+' isn\'t '+an(T)+' type.':e.name+' can\'t evolve any further.';},{min:6,lg:'stage2'});
});
REGIONS.forEach(function(r,ri){
  dp5('rf'+ri,'N','region','region','Name a fully evolved Pokémon that debuted in '+r+' (it must have evolved at least once)',function(e){return fullEvo(e)&&e.reg===ri;},function(e){return e.reg!==ri?e.name+' debuted in '+REGIONS[e.reg]+'.':e.evolves?e.name+' can still evolve.':e.name+' never evolved from anything.';},{min:6,lg:'stage2'});
  dp5('re'+ri,'N','region','region','Name a Pokémon that debuted in '+r+' and can still evolve',function(e){return e.evolves&&e.reg===ri;},function(e){return e.reg!==ri?e.name+' debuted in '+REGIONS[e.reg]+'.':e.name+' can\'t evolve any further.';},{min:6,lg:'stage2'});
});
/* forms */
var HASREG={},TYPEFORM={};
ENT.forEach(function(e){if(e.form){HASREG[e.id]=1;if(!sameTypes(e.types,e.base.types))TYPEFORM[e.id]=1;}});
ALT.forEach(function(e){if(!sameTypes(e.types,e.base.types))TYPEFORM[e.id]=1;});
dp5('rgf','N','special','forms','Name a Pokémon that has a regional form (Alolan, Galarian, Hisuian or Paldean)',function(e){return !!HASREG[e.id];},function(e){return e.name+' has no regional form.';});
dp5('tfm','N','special','forms','Name a Pokémon that has a form with a different type (Megas, regional forms and other forms all count)',function(e){return !!TYPEFORM[e.id];},function(e){return e.name+' has no form that changes its type.';});
dp5('mxt','L','forms5','forms','Name a Mega Evolution with a different typing from the regular Pokémon (name the exact Mega for more points)',function(e){return !!e.alt&&e.kind==='m'&&!sameTypes(e.types,e.base.types);},function(e){return e.alt?e.name+' keeps '+e.base.name+'\'s typing.':(ALTOF[e.id]||[]).some(function(a){return a.kind==='m';})?e.name+'\'s Mega keeps the same typing.':e.name+' can\'t Mega Evolve.';},{alts:true,altOnly:true,min:6});
dp5('fxt','L','forms5','forms','Name a Pokémon form with a different typing from the regular Pokémon, like Wash Rotom (not a Mega or regional form; name the exact form for more points)',function(e){return !!e.alt&&e.kind!=='m'&&!sameTypes(e.types,e.base.types);},function(e){return e.alt?e.name+' keeps '+e.base.name+'\'s typing.':e.name+' has no form like that.';},{alts:true,altOnly:true,min:6});
dp5('mxs','L','forms5','forms','Name a Mega Evolution with a base Speed of 110 or higher (name the exact Mega for more points)',function(e){return !!e.alt&&e.kind==='m'&&XD.st[e.xi][5]>=110;},function(e){return e.alt?e.name+'\'s base Speed is '+XD.st[e.xi][5]+'.':e.name+' has no Mega that fast.';},{alts:true,altOnly:true,min:6});
dp5('mxa','L','forms5','forms','Name a Mega Evolution with a base Attack or Sp. Atk of 150 or higher (name the exact Mega for more points)',function(e){return !!e.alt&&e.kind==='m'&&(XD.st[e.xi][1]>=150||XD.st[e.xi][3]>=150);},function(e){return e.alt?e.name+'\'s Attack is '+XD.st[e.xi][1]+' and its Sp. Atk is '+XD.st[e.xi][3]+'.':e.name+' has no Mega that strong.';},{alts:true,altOnly:true,min:6});
/* LEGENDARY: one of a kind */
var UTC={},UAB={};
(function(){
  var combo={},abl={};
  SPE.forEach(function(e){if(!e)return;var k=e.types.slice().sort().join('_'),r=rootOf(e);(combo[k]=combo[k]||{})[r]=1;XD.ab[e.id-1].forEach(function(a){(abl[a]=abl[a]||{})[r]=1;});});
  ENT.forEach(function(e){if(e.form){var k=e.types.slice().sort().join('_');(combo[k]=combo[k]||{})['f'+rootOf(e.base)]=1;}});
  SPE.forEach(function(e){if(!e)return;if(Object.keys(combo[e.types.slice().sort().join('_')]).length===1)UTC[e.id]=1;if(XD.ab[e.id-1].some(function(a){return Object.keys(abl[a]).length===1;}))UAB[e.id]=1;});
})();
dp5('utc','L','unique','unique','Name a Pokémon whose type combination belongs to its evolution line alone',function(e){return !!UTC[e.id];},function(e){return 'Another evolution line shares '+e.name+'\'s '+typeList(e)+' typing.';},{min:6});
dp5('uab','L','unique','unique','Name a Pokémon with an Ability that no other evolution line has (Hidden Abilities count)',function(e){return !!UAB[e.id];},function(e){return 'Every Ability '+e.name+' can have also shows up in another evolution line.';},{min:6});
dp5('ut1','L','unique','unique','Name a Pokémon whose type combination belongs to its evolution line alone and that isn\'t Legendary or Mythical',function(e){return !!UTC[e.id]&&!e.leg&&!e.myth;},function(e){return e.leg||e.myth?e.name+' is '+(e.leg?'Legendary':'Mythical')+', which doesn\'t count.':'Another evolution line shares '+e.name+'\'s '+typeList(e)+' typing.';},{min:6});
/* the Mega question also counts the newer Mega Evolutions */
(function(){var mg=NORMALP.filter(function(p){return p.id==='mg';})[0],t0=mg.test;mg.test=function(e){return t0(e)||(Q5ON()&&(ALTOF[e.id]||[]).some(function(a){return a.kind==='m';}));};})();
