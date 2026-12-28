#!/usr/bin/env node
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import { execFileSync } from "node:child_process";

const root=process.cwd(), engine=process.env.EXPLAINER_ROOT, python=process.env.EXPLAINER_PYTHON||"python3";
const voice=process.env.ARTICLE_VIDEO_VOICE||"ar-SA-HamedNeural";
const sections=["web-development","artificial-intelligence","digital-marketing","productivity"];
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
 const blocks=m.body.replace(/\r/g,"").split(/(?=^#{2,4}\s+)/m),scenes=[];
 const intro=paragraph(blocks[0]||"");if(intro)scenes.push({title:"الفكرة الأساسية",body:trimWords(intro,32)});
 let conclusion=false;
 for(const b of blocks.slice(1)){const lines=b.split("\n"),h=(lines.shift()||"").match(/^#{2,4}\s+(.+)$/);if(!h)continue;const heading=clean(h[1]);if(/(الخلاصة|الخاتمة|conclusion|summary)/i.test(heading)){conclusion=true;continue;}const p=paragraph(lines.join("\n"));if(!p)continue;scenes.push({title:trimWords(heading,9),body:trimWords(p,32)});if(scenes.length===6)break;}
 if(!conclusion||scenes.length<2)return null;
 const narration=trimWords([m.title,m.description,...scenes.map(s=>s.title+". "+s.body)].filter(Boolean).join(". "),165);
 if(narration.split(/\s+/).length<45)return null;
 return {title:m.title,url:m.url.startsWith("/")?m.url:"/"+m.url,date:m.date||path.basename(file).slice(0,10),slug:path.basename(file,".md"),hash:crypto.createHash("sha256").update(source).digest("hex"),scenes,narration,file};
}
function safeJson(v){return JSON.stringify(v).replace(/</g,"\\u003c").replace(/>/g,"\\u003e").replace(/&/g,"\\u0026");}
function sceneHtml(d){
 const js=[
 "const D="+safeJson(d)+";const c=document.getElementById('s'),x=c.getContext('2d'),W=1920,H=1080;",
 "function lines(t,y,font,color,width,lh,max){x.font=font;const a=String(t||'').split(/\\s+/),out=[];let line='';for(const w of a){const n=line?line+' '+w:w;if(line&&x.measureText(n).width>width){out.push(line);line=w}else line=n}if(line)out.push(line);if(out.length>max){out.length=max;out[max-1]+='…'}x.font=font;x.fillStyle=color;x.textAlign='center';x.direction='rtl';out.forEach((v,i)=>x.fillText(v,W/2,y+i*lh));return y+out.length*lh}",
 "function draw(t){t=Math.max(0,Math.min(D.duration,Number(t)||0));const i=Math.min(D.scenes.length-1,Math.floor(t/D.duration*D.scenes.length)),s=D.scenes[i];const g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#07111f');g.addColorStop(.6,'#111c30');g.addColorStop(1,'#17152b');x.fillStyle=g;x.fillRect(0,0,W,H);x.save();x.globalAlpha=.12;x.strokeStyle='#8ba6c5';for(let q=0;q<W;q+=80){x.beginPath();x.moveTo(q,0);x.lineTo(q,H);x.stroke()}for(let q=0;q<H;q+=80){x.beginPath();x.moveTo(0,q);x.lineTo(W,q);x.stroke()}x.restore();x.save();x.globalAlpha=.2;x.fillStyle='#d8ae58';x.beginPath();x.arc(1550,250,160+Math.sin(t)*10,0,Math.PI*2);x.fill();x.restore();x.direction='rtl';x.textAlign='right';x.fillStyle='#e7c27a';x.font='700 30px Arial';x.fillText('لاراش ويب ديف • شرح مرئي',1740,110);x.fillRect(180,150,1560,3);const end=lines(D.title,390,'800 78px Arial','#fff',1450,100,3);lines(s.title,Math.max(590,end+35),'700 48px Arial','#e7c27a',1450,64,2);lines(s.body,Math.max(700,end+130),'38px Arial','#e5eaf0',1370,56,4);x.fillStyle='rgba(255,255,255,.15)';x.fillRect(180,970,1560,8);x.fillStyle='#d8ae58';x.fillRect(180,970,1560*t/D.duration,8);x.direction='ltr';x.textAlign='left';x.fillStyle='#d7dfeb';x.font='24px Arial';x.fillText((i+1)+' / '+D.scenes.length,180,1030);}",
 "window.DUR=D.duration;window.EXPLAINER_META={id:D.slug,title:D.title,duration:D.duration};window.seekTo=draw;document.fonts.ready.then(()=>{draw(0);window.READY=true;});"
 ].join("\n");
 const title=d.title.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
 return "<!doctype html><html lang=\"ar\" dir=\"rtl\"><head><meta charset=\"utf-8\"><title>"+title+"</title><style>html,body{margin:0;width:100%;height:100%;overflow:hidden;background:#07111f}canvas{display:block;width:100vw;height:100vh}</style></head><body><canvas id=\"s\" width=\"1920\" height=\"1080\"></canvas><script>"+js+"</script></body></html>";
}
function run(cmd,args){execFileSync(cmd,args,{stdio:"inherit"});}
function duration(file){const s=execFileSync("ffprobe",["-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",file],{encoding:"utf8"}).trim();const n=Number(s);if(!Number.isFinite(n)||n<5)throw Error("Bad audio duration");return Math.ceil(n+1.5);}
function toVtt(s){const blocks=s.trim().split(/\r?\n\s*\r?\n/).filter(Boolean);return "WEBVTT\n\n"+blocks.map(b=>b.split(/\r?\n/).filter(l=>!/^\d+$/.test(l.trim())).map(l=>l.replace(/(\d{2}:\d{2}:\d{2}),(\d{3})/g,"$1.$2")).join("\n")).join("\n\n")+"\n";}
async function main(){
 if(!engine||!fs.existsSync(path.join(engine,"core/render/render-video.mjs")))fail("Missing EXPLAINER_ROOT.");
 const args=process.argv.slice(2),get=(k,d)=>{const i=args.indexOf(k);return i>=0?args[i+1]:d;},limit=Math.max(1,Math.min(10,Number(get("--limit","3"))||3)),tag=get("--release-tag","");
 if(!tag)fail("A unique --release-tag is required.");
 fs.mkdirSync(output,{recursive:true});fs.mkdirSync(path.dirname(manifestPath),{recursive:true});
 const manifest=fs.existsSync(manifestPath)?JSON.parse(fs.readFileSync(manifestPath,"utf8")):{},candidates=[];
 for(const section of sections){const dir=path.join(root,"content",section);if(!fs.existsSync(dir))continue;for(const name of fs.readdirSync(dir).filter(n=>n.endsWith(".md")&&n!=="_index.md")){const file=path.join(dir,name),a=extract(fs.readFileSync(file,"utf8"),file);if(!a)continue;if(!args.includes("--force")&&manifest[a.url]?.sourceHash===a.hash)continue;candidates.push(a);}}
 candidates.sort((a,b)=>String(b.date).localeCompare(String(a.date))||a.file.localeCompare(b.file));const batch=candidates.slice(0,limit);
 if(!batch.length){console.log("No published article requires a new video.");return;}
 for(const a of batch){
  console.log("Rendering "+a.title);const work=fs.mkdtempSync(path.join(os.tmpdir(),"larache-video-")),script=path.join(work,"narration.txt"),wav=path.join(work,"voice.wav"),srt=path.join(work,"captions.srt"),html=path.join(work,"index.html");
  fs.writeFileSync(script,a.narration);const d={title:a.title,slug:a.slug,scenes:a.scenes,duration:60};fs.writeFileSync(html,sceneHtml(d));
  run(python,[path.join(engine,"core/audio/tts_align.py"),"--script-file",script,"--lang","ar","--voice",voice,"--rate","-5%","--out-wav",wav,"--out-srt",srt]);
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
