const acorn=require("acorn"),fs=require("fs");const p=process.argv[2];
for(let rnd=0;rnd<8;rnd++){
  let s=fs.readFileSync(p,"utf8");const m=/<script>([\s\S]*?)<\/script>\s*<\/body>/.exec(s);let code=m[1];const off=m.index+"<script>".length;
  const ast=acorn.parse(code,{ecmaVersion:2020});const res=[];
  (function top(body){for(const n of body){if(n.type==="FunctionDeclaration")res.push([n.id.name,n.start,n.end]);
    if(n.type==="ExpressionStatement"){const e=n.expression;if(e.type==="CallExpression"&&e.callee.type==="FunctionExpression"&&e.callee.body.body.length>200)top(e.callee.body.body);}}})(ast.body);
  const dead=res.filter(f=>(s.match(new RegExp("(?<![\\w$])"+f[0].replace(/\$/g,"\\$")+"(?![\\w$])","g"))||[]).length===1);
  if(!dead.length)break;
  console.log("round",rnd,dead.map(d=>d[0]).join(" "));
  dead.sort((a,b)=>b[1]-a[1]).forEach(f=>{code=code.slice(0,f[1])+code.slice(f[2]);});
  fs.writeFileSync(p,s.slice(0,off)+code+s.slice(off+m[1].length));
}
