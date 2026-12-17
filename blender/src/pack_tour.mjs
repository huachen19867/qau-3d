import fs from 'node:fs'
import {build} from 'esbuild'
import {gzipSync} from 'node:zlib'
import {chromium} from 'playwright-core'
import {pathToFileURL} from 'node:url'
const read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'')
const json=p=>JSON.parse(read(p))
const partial=process.argv.includes('--preview')
const uri=f=>'data:image/'+(f.endsWith('.png')?'png':f.endsWith('.webp')?'webp':'jpeg')+';base64,'+fs.readFileSync(f).toString('base64')
const media={}
for(const [k,f] of Object.entries({pine:'tools/package/src/lib/assets/leaves/pine_color.png',oak:'tools/package/src/lib/assets/leaves/oak_color.png',stone:'refs/granular_concrete.jpg',wear:'refs/concrete_floor_02.jpg',road:'refs/aerial_asphalt_01.jpg'}))media[k]=uri(f)
const images={},renders={},urls={}
const blocks=json('cache/fitted.json').filter(b=>b.name!=='海都餐厅'||b.floors!==4)
const seen=new Set()
for(const b of blocks){
 if(seen.has(b.name))b.name+=' · 东翼'
 seen.add(b.name)
 b.p=b.p.map(t=>t.map(v=>Number(v.toFixed(1))))
}
for(const [name,id,x,z,w,d] of [['图书馆',0,835,1245,80,38],['办公楼',2,835,1226,36,21],['体育场',12,838,811,95,150],['文体馆',28,654,946,60,83],['南门',14,833,1668,43,13],['文苑桥',27,670,1130,15,24],['毓秀桥',10,1060,1141,16,28],['知音广场',11,1014,1006,43,43],['虹子广场',3,835,1335,52,25],['西苑游园',29,165,1108,48,41]])blocks.push({name,id,p:[[-1,-1],[1,-1],[1,1],[-1,1]].map(([i,j])=>[x+i*w/2,z+j*d/2])})
blocks.sort((a,b)=>a.name.localeCompare(b.name,'zh-CN',{numeric:true}))
const lake=json('../src/survey.json').p['546402499']
const refs=['library-0','library-4','library-5','library-6','library-8','drone2','drone6','spring3','south','west','gallery','north','research','sport','agronomy',...[1,4,5,7,8,9,12,13].map(i=>'scenes'+i)]
for(const t of ['south','west'])urls[t]=read('refs/'+t+'-url.txt').trim()
for(const t of ['gallery','north','research','sport','agronomy'])urls[t]=json('refs/'+t+'.json').href
fs.mkdirSync('cache/tour',{recursive:true})
let browser,page
async function packed(f,w=1480){
 const dest='cache/tour/'+f.split('/').at(-1)+'.webp'
 if(!fs.existsSync(dest)||fs.statSync(dest).mtimeMs<fs.statSync(f).mtimeMs){
  if(!browser){
   browser=await chromium.launch(process.env.QAU_BROWSER?{executablePath:process.env.QAU_BROWSER}:{channel:'msedge'})
   page=await browser.newPage()
  }
  await page.goto(pathToFileURL(f).href)
  const bytes=await page.evaluate(async w=>{
   const im=document.images[0];await im.decode()
   const c=document.createElement('canvas');c.width=Math.min(w,im.naturalWidth);c.height=Math.round(im.naturalHeight*c.width/im.naturalWidth)
   const ctx=c.getContext('2d');ctx.imageSmoothingQuality='high';ctx.drawImage(im,0,0,c.width,c.height)
   return c.toDataURL('image/webp',.86).split(',')[1]
  },w)
  fs.writeFileSync(dest,Buffer.from(bytes,'base64'))
 }
 return uri(dest)
}
try{
 for(const f of refs)images[f+'.jpg']=await packed('refs/'+f+'.jpg')
 images['../../research/campus.jpg']=await packed('../research/campus.jpg',3200)
 for(const i of [1,2,4,5,8,10,11,13,14,15,16,17,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39]){
  const f='交付/成图/城阳-'+String(i).padStart(2,'0')+'.jpg'
  if(partial&&!fs.existsSync(f))continue
  renders[i]=await packed(f,1600)
 }
}finally{await browser?.close()}
const old=read('src/light.mjs')
const source=read('src/twins.mjs')
const presets=old.slice(old.indexOf('const $='),old.indexOf('let renderer'))
const header=source.slice(0,source.indexOf("$('walls').onchange")).replace('/* presets */',()=>presets)
const renderer=read('src/engine.mjs')
const contents=header+'\n'+read('src/tour.mjs')+'\n'+renderer
const buildJS=await build({stdin:{contents,resolveDir:process.cwd()},bundle:true,format:'iife',minify:true,write:false,legalComments:'inline'})
function embed(id,val){return '<script type="application/json" id="'+id+'">'+val+'</script>'}
const blocksHTML='<!--'+read('../research/Three-LICENSE.txt')+read('tools/package/LICENSE')+'-->'+embed('mesh',gzipSync(fs.readFileSync('cache/release.bin'),{level:8}).toString('base64'))+embed('media',JSON.stringify(media))+embed('parts',read('cache/release.json'))+embed('data',JSON.stringify({images,renders,blocks,lake,urls}))
const html=read('src/tour.html').replace('<!-- data -->',()=>blocksHTML).replace('/* script */',()=>buildJS.outputFiles[0].text.replaceAll('</script>','<\\/script>'))
fs.writeFileSync(partial?'cache/preflight.html':'交付/青农大城阳.html',html)
console.log('size',Buffer.byteLength(html),'locations',blocks.length,'references',Object.keys(images).length,'renders',Object.keys(renders).length)

// Still-only edition for machines without accelerated graphics. Reuse navigation, captions and offline photos.
if(!partial){
 const start=header.indexOf('const $=')
 const lean=header.slice(start,header.indexOf('const tex='))+'\n'+read('src/tour.mjs')+`
 failed=true;toggleStill(true);$('loading').hidden=true;$('map').hidden=true
 document.querySelector('.opt').hidden=true
 $('hint').hidden=true
 $('hide').onclick=()=>{$('hide').textContent=$('main').classList.toggle('wide')?'展开对照':'收起对照'}
 `
 const built=await build({stdin:{contents:lean,resolveDir:process.cwd()},bundle:true,format:'iife',minify:true,write:false})
 const mini=read('src/tour.html').replace('城阳校区漫游','城阳校区影集').replace('class="campus">城阳校区','class="campus">城阳校区 · 影集').replace('西苑推测窗墙可以单独隐藏。','').replace('切换到成图会显示所在区域的固定机位。','这里是固定机位影集。').replace('按左右键换景，按 R 复位，按 M 打开楼栋索引。','按左右键换景。旋转和找楼请打开三维版。').replace('<!-- data -->',()=>embed('data',JSON.stringify({images,renders,blocks:[],lake:[],urls}))).replace('/* script */',()=>built.outputFiles[0].text.replaceAll('</script>','<\\/script>'))
 fs.writeFileSync('交付/仅看成图与实拍.html',mini)
 console.log('no WebGL edition',Buffer.byteLength(mini))
}

