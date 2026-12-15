from playwright.sync_api import sync_playwright
import json
JS=r"""
async()=>{
 const B='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/';
 const out={};const cv=document.createElement('canvas');cv.width=96;cv.height=96;const cx=cv.getContext('2d',{willReadFrequently:true});
 async function one(id){return new Promise(res=>{const im=new Image();im.crossOrigin='anonymous';im.onload=()=>{cx.clearRect(0,0,96,96);cx.drawImage(im,0,0);const d=cx.getImageData(0,0,96,96).data;const m={};
   for(let i=0;i<d.length;i+=4){if(d[i+3]<128)continue;const px=(i>>2)%96,py=(i>>2)/96|0;let edge=px===0||py===0||px===95||py===95;if(!edge){for(const o of [-4,4,-384,384,-388,-380,380,388]){if(d[i+o+3]<128){edge=true;break;}}}if(edge)continue;const k=((d[i]>>3)<<10)|((d[i+1]>>3)<<5)|(d[i+2]>>3);m[k]=(m[k]||0)+1;}out[id]=Object.entries(m).map(e=>[+e[0],e[1]]);res();};im.onerror=()=>{out[id]=[];res();};im.src=B+id+'.png';});}
 const ids=[];for(let i=1;i<=1025;i++)ids.push(i);
 for(let k=0;k<ids.length;k+=24)await Promise.all(ids.slice(k,k+24).map(one));
 return out;}
"""
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=br.new_page();pg.goto("file:///tmp/bt/q.html");pg.wait_for_timeout(1000)
    out=pg.evaluate(JS);json.dump(out,open('/tmp/pk/pal.json','w'));print(len(out),sum(1 for v in out.values() if not v));br.close()
