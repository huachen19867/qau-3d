// Launch a clean, UI-free copy of the Three renderer. No user browser profile or server.
import fs from 'node:fs'
import {build} from 'esbuild'
import {chromium} from 'playwright-core'
import {pathToFileURL} from 'node:url'
import {spawn,execFileSync} from 'node:child_process'
import {once} from 'node:events'
import {shots,setup,total} from './paths.mjs'
const dir=new URL('../../',import.meta.url)
process.chdir((await import('node:url')).fileURLToPath(dir))
const read=p=>fs.readFileSync(p,'utf-8').replace(/^\ufeff/,'')
const mode=process.argv[2]||'proof',prod=mode==='record',full=prod||mode==='still',size=full?[1920,872]:[864,392]
const ff=execFileSync('python',['-X','utf8','-c','import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())'],{encoding:'utf8'}).trim()
const src=read('src/engine.mjs').replaceAll('\r','')
const head=read('src/twins.mjs').split('let renderer,')[1].split("$('walls').onchange")[0]
const common='import * as T from "three";import {HDRLoader} from "three/examples/jsm/loaders/HDRLoader.js";import {shots,setup} from "./film/src/paths.mjs"; const $=id=>document.getElementById(id);let renderer,'+head
const eng=src.slice(src.indexOf('function finish'),src.indexOf('controls=new OrbitControls'))
 .replace('const mat=finish', 'env.clock={value:0};const mat=finish')
 .replace('uniform sampler2D tile','uniform float clock;uniform sampler2D tile')
 .replace('float drift=valueN(uvp*vec2(.82,5.53))-.5;', 'float drift=valueN(uvp*vec2(.82,5.53)+vec2(clock*.52,clock*.9))-.5;')
 .replace('uv.y+=.017*drift','uv.y+=.011*drift')
 .replace('uvp*vec2(3.2,16.)','uvp*vec2(3.2,16.)-clock*1.39')
 .replace('wp=(modelMatrix*obj).xyz;', 'wp=(modelMatrix*obj).xyz; if (wp.y>17.1 && wp.y<20.32 && wp.z>1342.8 && wp.z<1344.5 && wp.x>835.1 && wp.x<839.)transformed.z+=.13*(wp.x-835.)*sin(wp.x*2.7+wp.y*.87-clock*5.7);')
 .replace('attribute float finishId','uniform float clock;attribute float finishId')
 .replace('if(!leaf)continue','continue')
 .replace('antialias:true,alpha:true','antialias:false,alpha:false,preserveDrawingBuffer:true')
 .replace('Math.min(1.45,Math.max(1,devicePixelRatio))','1')
 .replace('2048,2048','4096,4096')
 .replace('0xe0edff,0xe0cebd,1.49','0xd8e8ff,0xe3ceb7,1.47')
 .replace('scene.fog=new T.FogExp2(0xd9e3e8,.00072)','scene.fog=new T.FogExp2(0xd9e3e8,.00195)')
const reflect=src.slice(src.indexOf('const reflectCam')).replace(/const lake=[\s\S]*?env.spec.value=0/,'const lake=[2,3,12].includes(selected);env.spec.value=0').replace(/if\(!high\|\|drag\|\|dist[^\n]+/,'if(!lake&&selected!==4)return')
const js=(await build({stdin:{contents:common+'\n'+eng+'\nawait configure()}\n'+reflect+'\n'+read('film/src/cinema.mjs'),resolveDir:process.cwd()},bundle:true,format:'iife',write:false})).outputFiles[0].text
const original=read('交付/青农大城阳.html')
const hdr=fs.readFileSync('refs/sky.hdr').toString('base64')
const html='<!doctype html><meta charset="utf-8"><canvas id="view"></canvas><script id="hdr" type="application/json">'+hdr+'</script>'+['mesh','parts','media'].map(id=>'<script type="application/json" id="'+id+'">'+original.split('id="'+id+'">')[1].split('</script>')[0]+'</script>').join('')+'<script>const W='+size[0]+',H='+size[1]+';'+js.replaceAll('</script>','<\\/script>')+'</script>'
fs.writeFileSync('film/cache/stage.html',html)
const browser=await chromium.launch({executablePath:process.env.LOCALAPPDATA+'/ms-playwright/chromium_headless_shell-1228/chrome-headless-shell-win64/chrome-headless-shell.exe',args:['--enable-gpu','--use-angle=d3d11','--ignore-gpu-blocklist','--disable-background-timer-throttling']})
try{
 const page=await browser.newPage()
 page.on('pageerror',e=>console.error(e.message,e.stack?.slice(-420)))
 page.on('console',m=>{if(!m.text().includes('GPU stall'))console.log(m.text().slice(0,2000))})
 await page.goto(pathToFileURL('film/cache/stage.html').href)
 await page.waitForFunction(()=>window.ready||window.fail,null,{timeout:30000})
 if(await page.evaluate(()=>window.fail))throw Error('WebGL scene setup failed')
 const list=process.argv[3]?process.argv[3].split(',').map(Number):shots.map((_,i)=>i)
 const begint=Date.now()
 for(const i of list){
  const t=Date.now(),n=shots[i][1],p='film/cache/cut'+String(i).padStart(2,'0')
  let enc
  if(prod){
    enc=spawn(ff,['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-framerate','24','-i','pipe:0','-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','12','-preset','veryfast','-threads','4',p+'.mp4'],{stdio:['pipe','inherit','inherit'],windowsHide:true})
  }
  const frames=prod?Array.from({length:n},(_,i)=>i):process.argv[4]?process.argv[4].split(',').map(v=>Math.round(v*(n-1))):[0,n/2,n-1]
  for(const f of frames){
   const str=await page.evaluate(([i,f])=>window.make(i,f),[i,f])
   const bytes=Buffer.from(str.split(',')[1],'base64')
   if(prod){if(!enc.stdin.write(bytes))await once(enc.stdin,'drain')}
   else fs.writeFileSync(p+'-'+String(f).padStart(3,'0')+'.jpg',bytes)
   if(prod&&f%30===0)console.log('frame',i,f,Date.now()-t)
  }
  if(prod){enc.stdin.end();if((await once(enc,'close'))[0]!==0)throw Error('ffmpeg')}
  console.log('shot',i,'ms',Date.now()-t,'elapsed',Date.now()-begint)
 }
}finally{await browser.close()}
