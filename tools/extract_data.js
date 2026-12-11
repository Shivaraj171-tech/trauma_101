// Extracts the structured teaching data embedded in docs/index.html into data/course_data.json
const fs=require('fs');
const html=fs.readFileSync(process.argv[2]||'docs/index.html','utf8');
function grab(name){
  const k=html.indexOf('const '+name+'=');
  if(k<0) throw new Error('missing '+name);
  let i=html.indexOf('=',k)+1; while(html[i]===' ')i++;
  const open=html[i], close=open==='['?']':'}'; let d=0,j=i,inStr=null;
  for(;j<html.length;j++){const c=html[j];
    if(inStr){ if(c==='\\'){j++;continue} if(c===inStr) inStr=null; continue }
    if(c==="'"||c==='"'||c==='`'){inStr=c;continue}
    if(c===open)d++; else if(c===close){d--; if(d===0)break}}
  return Function('return '+html.slice(i,j+1))();
}
const out={};
for(const n of ['steps','roles','cls','wins','dmap','cases','Q','G','RES','lanes']) { try{ out[n]=grab(n) }catch(e){ console.error(e.message) } }
fs.writeFileSync(process.argv[3]||'data/course_data.json',JSON.stringify(out,null,1));
console.log(Object.keys(out).map(k=>k+':'+(Array.isArray(out[k])?out[k].length:Object.keys(out[k]).length)).join(' '));
