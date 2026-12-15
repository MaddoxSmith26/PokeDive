(function(){
  var out=[],A=__Q.all(),by={};A.forEach(function(p){by[p.id]=p;});
  function J(id,raw){var j=__Q.judge(by[id],raw);out.push(id+' <- '+raw+': '+(j?(j.ok?'OK '+j.a+' ['+j.t+']'+(j.via?' via '+j.via:''):'NO '+j.msg):'unknown'));}
  J('ty15','Charizard');J('ty15','Mega Charizard X');J('ty15','charizard x');J('ty9','Charizard');J('ty9','Mega Charizard Y');J('ty5','Sandshrew');J('ty5','Alolan Sandshrew');
  J('ty10','Rotom');J('ty10','Wash Rotom');J('ty10','Rotom Wash');J('rg6','Raichu');J('rg6','Alolan Raichu');J('rg0','Mega Charizard X');
  J('mxt','Charizard');J('mxt','Mega Charizard X');J('mxt','Mega Blastoise');J('mxt','Pikachu');J('fxt','Rotom');J('fxt','Hoopa Unbound');J('fxt','Giratina');
  J('bh5','Mega Beedrill');J('bh5','Beedrill');J('ab22','Mega Gyarados');J('lc0','Charizard');J('lc1','Charizard');J('ls2','Charizard');J('ls1','Charizard');J('ls0','Metagross');
  J('evm','Pikachu');J('evm','Raichu');J('evm','Bulbasaur');J('evT','Gengar');J('evF','Crobat');J('evD','Umbreon');J('evH','Steelix');J('evM','Mamoswine');J('evS','Eevee');
  J('e2t','Charizard');J('e2t','Charmeleon');J('e3s','Machoke');J('esw','Azumarill');J('utc','Volcanion');J('utc','Charizard');J('uab','Slaking');J('tf9','Charizard');J('tf9','Charmander');J('te9','Charmander');J('rf0','Alakazam');
  J('wk5','Mega Charizard X');J('wk5','Charizard');J('szw200','Primal Groudon');J('bodino','Tyrantrum');J('bowhale','Wailord');J('lx4_0','Suicune');
  ['mxt','fxt','utc','ut1','uab','esw','evm','evS','evT','evF','evD','evH','evM','e2t','eks','e3s','rgf','tfm','mxs','mxa'].forEach(function(id){var P=__Q.pool(by[id]);out.push(id+' pool '+P.list.length+': '+P.list.slice(0,14).map(function(e){return e.name;}).join(', '));});
  out.push('look2: '+A.filter(function(p){return p.g5==='look2'&&p.s5;}).map(function(p){return p.q.replace('Name a mostly ','').replace(' Pokémon','')+' '+__Q.pool(by[p.id]).list.length;}).join(' | '));
  out.push('N typereg: '+A.filter(function(p){return p.g5==='typereg'&&p.s5==='N';}).map(function(p){return p.q.slice(7);}).join(' | '));
  out.push('L stage2/deep new: '+A.filter(function(p){return p.v5&&p.s5==='L'&&/stage2|deep/.test(p.g5);}).map(function(p){return p.id+' '+__Q.pool(p).list.length+(__Q.avail5(p,__Q.ALLF)?'':'x');}).join(' '));
  var P=__Q.pool(by['ty15']);out.push('dragon tiers: '+P.list.filter(function(e){return e.alt;}).map(function(e){return e.name+' '+P.map[e.k];}).join(', '));
  ['normal','legend'].forEach(function(m){var ps=__Q.pick(m);out.push('unlimited '+m+': '+ps.map(function(p){return '['+p.g5+'] '+p.q;}).join(' / '));});
  return out.join('\n');
})()
