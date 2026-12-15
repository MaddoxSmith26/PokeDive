from playwright.sync_api import sync_playwright
import json
JS=r"""
async()=>{
 const B='https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/';
 const names=['red','orange','yellow','green','blue','purple','pink','brown','black','gray','white'];
 function cls(r,g,b){
  const mx=Math.max(r,g,b),mn=Math.min(r,g,b),v=mx/255,s=mx?(mx-mn)/mx:0;let h=0;
  if(mx!==mn){const d=mx-mn;h=mx===r?((g-b)/d)%6:mx===g?(b-r)/d+2:(r-g)/d+4;h*=60;if(h<0)h+=360;}
  if(v<0.27||(v<0.36&&s<0.45))return 8;
  if(s<0.14)return v>0.8?10:9;
  if(s<0.24&&v>0.86)return 10;
  if(h<14||h>=340){if(v>0.72&&s<0.62)return 6;return (v<0.5&&s<0.7)?7:0;}
  if(h<45){if(s<0.4)return v>0.86?10:7;return (v>0.7&&s>0.52)?1:7;}
  if(h<70){if(v<0.6)return 7;if(s<0.32)return v>0.82?10:7;return 2;}
  if(h<165)return (s<0.25)?9:3;
  if(h<195)return (s<0.25)?9:(h<178?3:4);
  if(h<262)return (s<0.3)?9:4;
  if(h<295)return (s<0.2)?9:5;
  return (v<0.5)?5:6;
 }
 const out={};const cv=document.createElement('canvas');cv.width=96;cv.height=96;const cx=cv.getContext('2d',{willReadFrequently:true});
 async function one(id){return new Promise(res=>{const im=new Image();im.crossOrigin='anonymous';im.onload=()=>{cx.clearRect(0,0,96,96);cx.drawImage(im,0,0,96,96);const d=cx.getImageData(0,0,96,96).data;const c=new Array(11).fill(0);let n=0;
   for(let i=0;i<d.length;i+=4){if(d[i+3]<128)continue;n++;c[cls(d[i],d[i+1],d[i+2])]++;}out[id]=[n].concat(c);res();};im.onerror=()=>{out[id]=null;res();};im.src=B+id+'.png';});}
 const ids=[];for(let i=1;i<=1025;i++)ids.push(i);
 for(let k=0;k<ids.length;k+=24)await Promise.all(ids.slice(k,k+24).map(one));
 return out;}
"""
with sync_playwright() as P:
    br=P.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=br.new_page();pg.goto("file:///tmp/bt/q.html");pg.wait_for_timeout(1000)
    out=pg.evaluate(JS);json.dump(out,open('/tmp/pk/col.json','w'));print(len(out),sum(1 for v in out.values() if v is None));br.close()
