(function(){
  var out=[],A=__Q.all(),F=__Q.ALLF;
  ['N','L'].forEach(function(c){
    var g={};A.forEach(function(p){if(p.s5===c&&__Q.avail5(p,F)){(g[p.g5]=g[p.g5]||[]).push(p);}});
    var tot=0;out.push(c+': '+Object.keys(g).sort().map(function(k){tot+=g[k].length;return k+' '+g[k].length;}).join(', ')+' = '+tot);
    var un=A.filter(function(p){return p.s5===c&&!__Q.avail5(p,F);});out.push('  unavailable '+un.length+': '+un.slice(0,40).map(function(p){return p.id;}).join(' '));
  });
  // 120-day sim
  ['normal','legend'].forEach(function(m){
    var last={},minGap=999,gaps=[],gc={},worst='';
    for(var d=0;d<120;d++){
      var dt=new Date(Date.UTC(2026,11,16+d)).toISOString().slice(0,10),ps=__Q.dp(dt,m);
      if(ps.length!==7)out.push('BAD len '+dt+' '+ps.length);
      ps.forEach(function(p){gc[p.g5]=(gc[p.g5]||0)+1;if(last[p.id||p.q]!==undefined){var gap=d-last[p.id||p.q];gaps.push(gap);if(gap<minGap){minGap=gap;worst=p.id+' '+p.g5;}}last[p.id||p.q]=d;});
      if(d<3)out.push(m+' '+dt+':\n   '+ps.map(function(p){return '['+p.g5+'] '+p.q+' ('+(p.data?__Q.pool(p).list.length:p.list.length)+')';}).join('\n   '));
    }
    out.push(m+' 120d: repeats '+gaps.length+', min gap '+minGap+' ('+worst+'), under30 '+gaps.filter(function(x){return x<30;}).length+' | per group '+JSON.stringify(gc));
  });
  return out.join('\n');
})()
