import {build} from 'esbuild'
import fs from 'node:fs'
import {gzipSync} from 'node:zlib'
const read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'')
const old=read('src/light.mjs')
const list=old.slice(old.indexOf('const $='),old.indexOf('let renderer'))
if(!list.includes('const views='))throw Error('Missing upstream viewpoints')
const js=await build({stdin:{contents:read('src/axis.mjs').replace('/* presets */',()=>list),resolveDir:process.cwd()},bundle:true,format:'iife',minify:true,write:false,legalComments:'inline'})
const uri=gzipSync(fs.readFileSync('cache/axis.bin'),{level:8}).toString('base64')
const html=read('src/light.html')
 .replace('轻量三维与实景核对','东苑中轴精修').replace('公开资料复原　/　东苑与西苑','中轴精修　/　东苑与西苑')
 .replace('DATA_BLOCK',uri).replace('/* script */',()=>js.outputFiles[0].text.replaceAll('</script>','<\\/script>'))
 .replace('<header>','<!--'+read('../research/Three-LICENSE.txt')+'--><script type="application/json" id="parts">'+read('cache/axis.json')+'</script><header>')
 .replace(/<p><a href="六图核对[\s\S]*?<\/details>/,'<details><summary>模型范围与精度</summary><p>参考青岛农业大学航拍、校图和图书馆官网照片。窗墙构造、题字字形、台阶数量、树种与旗台位置为推估。树列为夏季示意，车辆与临时横幅省略。两翼窗格按外观推定，西苑沿用轻量体块。旧版 16 处同源影像的平面差为 2.0 至 16.1 米，中位数 5.4 米，不能用于评估新立面误差。底图 © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>。</p></details><p style="font-size:13px"><a href="青农大-轻量浏览.html">原轻量版</a>　<a href="refs/library-8.jpg">雪景航拍 ↗</a>　<a href="refs/library-4.jpg">旗台近照 ↗</a></p>')
 .replace('</style>','aside{font-size:14px}#note{line-height:1.76}nav{gap:5px}button{font-size:13px;padding:5px 10px}figure{margin-top:14px}img{max-height:32vh}h2{font-size:22px}#hint{font-size:12px}#view{background:linear-gradient(#70a3cc,#e0e8e9 65%)}@media(max-width:850px){aside{padding:12px 15px}nav{gap:4px}button{padding:4px 9px}}</style>')
 .replace('左键旋转　右键平移　滚轮缩放','拖动旋转　右键平移　滚轮缩放')
fs.writeFileSync('青农大-中轴精修.html',html)
console.log('bytes',Buffer.byteLength(html))

