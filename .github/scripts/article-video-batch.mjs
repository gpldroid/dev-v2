#!/usr/bin/env node
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { execFileSync } from "node:child_process";

const root=process.cwd(), engine=process.env.EXPLAINER_ROOT, python=process.env.EXPLAINER_PYTHON||"python3";
const voice=process.env.ARTICLE_VIDEO_VOICE||"ar-SA-HamedNeural";
const sections=["web-development","artificial-intelligence","digital-marketing","python"];
const output=path.join(root,"dist","article-videos"), manifestPath=path.join(root,"data","article_videos.json");
function fail(message){process.stderr.write(message+"\n");process.exit(1);}
function frontMatter(source,file){
 const match=source.match(/^---\s*\r?\n([\s\S]*?)\r?\n---\s*(?:\r?\n|$)/); if(!match) fail("Missing front matter: "+file);
 const raw=match[1], get=(key)=>{const m=raw.match(new RegExp("^"+key+":\\s*(.*)$","m"));if(!m)return"";const v=m[1].trim();if(v.startsWith('"')){try{return JSON.parse(v)}catch{return v.slice(1,-1)}}if(v.startsWith("'"))return v.slice(1,-1);return v.replace(/\s+#.*$/,"")};
 return {body:source.slice(match[0].length),title:get("title"),description:get("description"),url:get("url"),date:get("date"),draft:get("draft")};
}
function clean(s){return s.replace(/\x60{3}[\s\S]*?\x60{3}/g," ").replace(/~~~[\s\S]*?~~~/g," ").replace(/!\[[^\]]*\]\([^)]*\)/g," ").replace(/\[([^\]]+)\]\([^)]*\)/g,"$1").replace(/https?:\/\/\S+/g," ").replace(/<[^>]*>/g," ").replace(/\x60([^\x60]+)\x60/g,"$1").replace(/\*\*([^*]+)\*\*/g,"$1").replace(/\*([^*]+)\*/g,"$1").replace(/__([^_]+)__/g,"$1").replace(/_([^_]+)_/g,"$1").replace(/^\s{0,3}(?:[-*+]|\d+\.)\s+/gm,"").replace(/^\s*\|.*\|\s*$/gm," ").replace(/\s+/g," ").trim();}
function trimWords(s,n){const a=s.split(/\s+/).filter(Boolean);return a.length>n?a.slice(0,n).join(" ")+"…":s;}
function paragraph(block){for(const p of block.split(/\r?\n\s*\r?\n/)){const t=clean(p);if(t.length>=45)return t;}return"";}
function extract(source,file){
 const m=frontMatter(source,file);if(!m.title||!m.url||m.draft==="true")return null;
 const conclusionPattern=/(?:^|\n)\s*(?:#{1,6}\s*)?(?:\*\*|__)?(?:الخلاصة|الخاتمة|conclusion|summary)(?:\s*[:：])?(?:\*\*|__)?\s*/im;
 const conclusion=m.body.match(conclusionPattern);if(!conclusion)return null;
 const articleBody=m.body.slice(0,conclusion.index===undefined?m.body.length:conclusion.index);
 const blocks=articleBody.replace(/\r/g,"").split(/(?=^#{2,4}\s+)/m),scenes=[];
 const intro=paragraph(blocks[0]||"");if(intro)scenes.push({title:"الفكرة الأساسية",body:trimWords(intro,32)});
 for(const b of blocks.slice(1)){
  const lines=b.split("\n"),h=(lines.shift()||"").match(/^#{2,4}\s+(.+)$/);if(!h)continue;
  const heading=clean(h[1]),p=paragraph(lines.join("\n"));if(!p)continue;
  scenes.push({title:trimWords(heading,9),body:trimWords(p,32)});if(scenes.length===6)break;
 }
 if(scenes.length<2)return null;
 const narration=trimWords([m.title,m.description,...scenes.map(s=>s.title+". "+s.body)].filter(Boolean).join(". "),165);
 if(narration.split(/\s+/).length<45)return null;
 return {title:m.title,url:m.url.startsWith("/")?m.url:"/"+m.url,date:m.date||path.basename(file).slice(0,10),slug:path.basename(file,".md"),hash:crypto.createHash("sha256").update(source).digest("hex"),scenes,narration,file};
}
function safeJson(v){return JSON.stringify(v).replace(/</g,"\\u003c").replace(/>/g,"\\u003e").replace(/&/g,"\\u0026");}
function sceneHtml(d){
 const script=[
  "const D="+safeJson(d)+";const canvas=document.getElementById('s'),x=canvas.getContext('2d'),portrait=window.innerHeight>window.innerWidth,W=portrait?1080:1920,H=portrait?1920:1080;canvas.width=W;canvas.height=H;const teacher=new Image();teacher.src=D.teacherData||'';",
  "function wrap(text,width,font,max){x.font=font;const words=String(text||'').split(/\\s+/),out=[];let line='';for(const word of words){const next=line?line+' '+word:word;if(line&&x.measureText(next).width>width){out.push(line);line=word}else line=next}if(line)out.push(line);if(out.length>max){out.length=max;out[max-1]=out[max-1].replace(/[.…]*$/,'')+'…'}return out}",
  "function layout(t){const time=Math.max(0,Math.min(D.duration,Number(t)||0)),i=Math.min(D.scenes.length-1,Math.floor(time/D.duration*D.scenes.length)),scene=D.scenes[i],titleFont=portrait?'700 64px Arial':'700 78px Arial',headFont=portrait?'700 48px Arial':'700 48px Arial',bodyFont=portrait?'38px Arial':'38px Arial',titleY=portrait?390:320,titleLH=portrait?82:94,titleLines=wrap(D.title,portrait?850:1450,titleFont,portrait?3:2),titleEnd=titleY+titleLines.length*titleLH,headY=portrait?850:Math.max(570,titleEnd+75),headLH=portrait?70:66,headLines=wrap(scene.title,portrait?850:(D.style==='animated_characters'?1000:1450),headFont,2),headEnd=headY+headLines.length*headLH,bodyY=portrait?1120:Math.max(740,headEnd+70),bodyLH=portrait?64:58,bodyLines=wrap(scene.body,portrait?850:(D.style==='animated_characters'?1000:1380),bodyFont,portrait?5:3);return{time,i,scene,titleFont,headFont,bodyFont,titleY,titleLH,titleLines,titleEnd,headY,headLH,headLines,headEnd,bodyY,bodyLH,bodyLines}}",
  "function paint(texts,y,font,color,lineHeight,centerX){x.font=font;x.fillStyle=color;x.textAlign='center';x.direction='rtl';texts.forEach((line,i)=>x.fillText(line,centerX||W/2,y+i*lineHeight))}",
  "function draw(t){const a=layout(t),time=a.time,g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#07111f');g.addColorStop(.6,'#111c30');g.addColorStop(1,'#17152b');x.fillStyle=g;x.fillRect(0,0,W,H);x.save();x.globalAlpha=.12;x.strokeStyle='#8ba6c5';x.lineWidth=1;for(let q=0;q<W;q+=portrait?60:80){x.beginPath();x.moveTo(q,0);x.lineTo(q,H);x.stroke()}for(let q=0;q<H;q+=portrait?60:80){x.beginPath();x.moveTo(0,q);x.lineTo(W,q);x.stroke()}x.restore();x.save();x.globalAlpha=.2;x.fillStyle='#d8ae58';x.beginPath();x.arc(W*.82+Math.sin(time*.7)*W*.045,H*.22+Math.cos(time*.7)*H*.025,(portrait?125:165)+Math.sin(time)*9,0,Math.PI*2);x.fill();x.restore();x.direction='rtl';x.textAlign='right';x.fillStyle='#e7c27a';x.font=portrait?'700 26px Arial':'700 30px Arial';x.fillText('لاراش ويب ديف • شرح مرئي',W-150,portrait?100:110);x.fillRect(150,portrait?160:150,W-300,3);paint(a.titleLines,a.titleY,a.titleFont,'#ffffff',a.titleLH);const textCenter=D.style==='animated_characters'&&!portrait?W*.38:W/2;paint(a.headLines,a.headY,a.headFont,'#e7c27a',a.headLH,textCenter);paint(a.bodyLines,a.bodyY,a.bodyFont,'#e5eaf0',a.bodyLH,textCenter);if(D.style==='animated_characters'&&teacher.complete&&teacher.naturalWidth){const size=portrait?250:280,cx=portrait?W/2:W-290,cy=portrait?H-300:H-280,bob=Math.sin(time*2.8)*6,mouth=Math.abs(Math.sin(time*8))*12;x.save();x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=24;x.beginPath();x.arc(cx,cy+bob,size*.52,0,Math.PI*2);x.fillStyle='#d8ae58';x.fill();x.clip();x.drawImage(teacher,cx-size/2,cy-size/2+bob,size,size);x.restore();x.save();x.fillStyle='rgba(8,17,31,.8)';x.beginPath();x.ellipse(cx,cy+size*.13+bob,size*.07,Math.max(3,mouth),0,0,Math.PI*2);x.fill();x.restore();x.save();x.strokeStyle='rgba(231,194,122,.9)';x.lineWidth=5;x.beginPath();x.arc(cx,cy+bob,size*.58,-Math.PI*.8,Math.PI*.8);x.stroke();x.restore();}const barY=H-(portrait?150:110);x.fillStyle='rgba(255,255,255,.15)';x.fillRect(150,barY,W-300,8);x.fillStyle='#d8ae58';x.fillRect(150,barY,(W-300)*time/D.duration,8);x.direction='ltr';x.textAlign='left';x.fillStyle='#d7dfeb';x.font='24px Arial';x.fillText((a.i+1)+' / '+D.scenes.length,150,H-45)}",
  "function snapshot(t){const a=layout(t),left=portrait?115:180,right=W-left,brandY=portrait?58:60,brandX0=W-(portrait?620:570),narrow=D.style==='animated_characters'&&!portrait,textLeft=narrow?180:left,textRight=narrow?1280:right,teacherX=portrait?W/2:W-290,teacherY=portrait?H-300:H-280,teacherSize=portrait?250:280,obstacles=D.style==='animated_characters'?[{x0:teacherX-teacherSize*.58,y0:teacherY-teacherSize*.58,x1:teacherX+teacherSize*.58,y1:teacherY+teacherSize*.58,alpha:1,label:'teacher portrait'}]:[];return{width:W,height:H,obstacles,texts:[{text:'لاراش ويب ديف',x0:brandX0,y0:brandY,x1:W-130,y1:brandY+55,alpha:1,role:'normal'},{text:D.title,x0:left,y0:a.titleY-85,x1:right,y1:a.titleEnd+12,alpha:1,role:'normal'},{text:a.scene.title,x0:textLeft+15,y0:a.headY-48,x1:textRight-15,y1:a.headEnd+12,alpha:1,role:'normal'},{text:a.scene.body,x0:textLeft+25,y0:a.bodyY-45,x1:textRight-25,y1:a.bodyY+a.bodyLines.length*a.bodyLH+12,alpha:1,role:'normal'},{text:(a.i+1)+' / '+D.scenes.length,x0:140,y0:H-82,x1:390,y1:H-25,alpha:1,role:'normal'}]}}",
  "window.DUR=D.duration;window.EXPLAINER_META={id:D.slug,title:D.title,duration:D.duration};window.seekTo=draw;window.__EXPLAINER_READCHECK__=function(t){draw(t);return snapshot(t)};Promise.all([document.fonts.ready,teacher.decode().catch(()=>null)]).then(()=>{draw(0);window.READY=true});"
 ].join("\n");
 const title=d.title.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
 return "<!doctype html><html lang=\"ar\" dir=\"rtl\"><head><meta charset=\"utf-8\"><title>"+title+"</title><style>html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#07111f}canvas{display:block;width:100vw;height:100vh}</style></head><body><canvas id=\"s\"></canvas><script>"+script+"</script></body></html>";
}
function run(cmd,args){execFileSync(cmd,args,{stdio:"inherit"});}
function runCapture(cmd,args){return execFileSync(cmd,args,{encoding:"utf8",stdio:["inherit","pipe","inherit"]});}
function duration(file){const s=execFileSync("ffprobe",["-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",file],{encoding:"utf8"}).trim();const n=Number(s);if(!Number.isFinite(n)||n<5)throw Error("Bad audio duration");return Math.ceil(n+1.5);}
function toVtt(s){const blocks=s.trim().split(/\r?\n\s*\r?\n/).filter(Boolean);return "WEBVTT\n\n"+blocks.map(b=>b.split(/\r?\n/).filter(l=>!/^\d+$/.test(l.trim())).map(l=>l.replace(/(\d{2}:\d{2}:\d{2}),(\d{3})/g,"$1.$2")).join("\n")).join("\n\n")+"\n";}
async function main(){
 if(!engine||!fs.existsSync(path.join(engine,"core/render/render-video.mjs")))fail("Missing EXPLAINER_ROOT.");
 const args=process.argv.slice(2),get=(k,d)=>{const i=args.indexOf(k);return i>=0?args[i+1]:d;},limit=Math.max(1,Math.min(10,Number(get("--limit","3"))||3)),tag=get("--release-tag",""),style=get("--style","animated_characters");
 if(!["classic","animated_characters"].includes(style))fail("Unsupported --style: "+style);
 const teacherPath=path.join(root,"static","images","article-video-teacher.svg");
 if(style==="animated_characters"&&!fs.existsSync(teacherPath))fail("Missing teacher portrait: "+teacherPath);
 const teacherData=style==="animated_characters"?"data:image/svg+xml;base64,"+fs.readFileSync(teacherPath).toString("base64"):"";
 if(!tag)fail("A unique --release-tag is required.");
 fs.mkdirSync(output,{recursive:true});fs.mkdirSync(path.dirname(manifestPath),{recursive:true});
 const manifest=fs.existsSync(manifestPath)?JSON.parse(fs.readFileSync(manifestPath,"utf8")):{},candidates=[];
 for(const section of sections){const dir=path.join(root,"content",section);if(!fs.existsSync(dir))continue;for(const name of fs.readdirSync(dir).filter(n=>n.endsWith(".md")&&n!=="_index.md")){const file=path.join(dir,name),a=extract(fs.readFileSync(file,"utf8"),file);if(!a)continue;if(!args.includes("--force")&&manifest[a.url]?.sourceHash===a.hash)continue;candidates.push(a);}}
 candidates.sort((a,b)=>String(b.date).localeCompare(String(a.date))||a.file.localeCompare(b.file));const batch=candidates.slice(0,limit);
 if(!batch.length){console.log("No published article requires a new video.");return;}
 for(const a of batch){
  console.log("Rendering "+a.title);const work=fs.mkdtempSync(path.join(os.tmpdir(),"larache-video-")),script=path.join(work,"narration.txt"),wav=path.join(work,"voice.wav"),srt=path.join(work,"captions.srt"),html=path.join(work,"index.html");
  fs.writeFileSync(script,a.narration);const d={title:a.title,slug:a.slug,scenes:a.scenes,duration:60,style,teacherData};fs.writeFileSync(html,sceneHtml(d));
  const ttsOutput=runCapture(python,[path.join(engine,"core/audio/tts_align.py"),"--script-file",script,"--lang","ar","--voice",voice,"--rate=-5%","--out-wav",wav,"--out-srt",srt]);
  process.stdout.write(ttsOutput);
  let ttsResult;
  try{ttsResult=JSON.parse(ttsOutput.trim().split(/\r?\n/).at(-1));}catch{fail("Arabic TTS returned invalid status JSON.");}
  if(!ttsResult?.ok||ttsResult.engine!=="edge-tts"||ttsResult.voice!==voice||ttsResult.fallbackReason||!(ttsResult.cues>0))fail("Neural Arabic TTS or word alignment unavailable; refusing to publish a silent or fallback-voice video.");
  d.duration=duration(wav);fs.writeFileSync(html,sceneHtml(d));
  run("node",[path.join(engine,"core/render/readcheck.mjs"),html,"--aspect","both"]);
  const mp4=path.join(output,a.slug+".mp4"),poster=path.join(output,a.slug+".webp");
  run("node",[path.join(engine,"core/render/render-video.mjs"),html,"--aspect","16:9","--fps","24","--duration",String(d.duration),"--out",mp4,"--poster",poster,"--audio",wav]);
  const captions=path.join(output,a.slug+".ar.vtt"),transcript=path.join(output,a.slug+".txt");
  fs.writeFileSync(captions,toVtt(fs.readFileSync(srt,"utf8")));fs.writeFileSync(transcript,a.narration+"\n");
  const base="https://github.com/"+process.env.GITHUB_REPOSITORY+"/releases/download/"+tag+"/";
  manifest[a.url]={video:base+path.basename(mp4),poster:base+path.basename(poster),captions:base+path.basename(captions),transcript:base+path.basename(transcript),sourceHash:a.hash,releaseTag:tag,generatedAt:new Date().toISOString()};
  fs.rmSync(work,{recursive:true,force:true});console.log("Done "+a.slug);
 }
 fs.writeFileSync(manifestPath,JSON.stringify(manifest,null,2)+"\n");
 console.log("BATCH_RESULT "+JSON.stringify({generated:batch.length,articles:batch.map(a=>a.url)}));
}
main().catch(e=>{console.error(e?.stack||e);process.exit(1)});
