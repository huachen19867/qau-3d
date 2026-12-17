import {build} from 'esbuild'
import fs from 'node:fs'
import {gzipSync} from 'node:zlib'
const read=p=>fs.readFileSync(p,'utf8').replace(/^\uFEFF/,'')
const old=read('src/light.mjs')
const list=old.slice(old.indexOf('const $='),old.indexOf('let renderer'))
if(!list.includes('const views='))throw Error('Missing upstream viewpoints')
const js=await build({stdin:{contents:read('src/twins.mjs').replace('/* presets */',()=>list),resolveDir:process.cwd()},bundle:true,format:'iife',minify:true,write:false,legalComments:'inline'})
const uri=gzipSync(fs.readFileSync('cache/twins.bin'),{level:8}).toString('base64')
const media={}
for(const [key,file] of Object.entries({pine:'tools/package/src/lib/assets/leaves/pine_color.png',oak:'tools/package/src/lib/assets/leaves/oak_color.png',stone:'refs/granular_concrete.jpg',wear:'refs/concrete_floor_02.jpg',road:'refs/aerial_asphalt_01.jpg'})){
 media[key]='data:image/'+(file.endsWith('.png')?'png':'jpeg')+';base64,'+fs.readFileSync(file).toString('base64')
}
const html=read('src/light.html')
 .replace('轻量三维与实景核对','城阳两苑细化').replace('公开资料复原　/　东苑与西苑','东苑与西苑　/　实拍对照')
 .replace('<header>','<script type="application/json" id="media">'+JSON.stringify(media)+'</script><header>')
 .replace('DATA_BLOCK',uri).replace('/* script */',()=>js.outputFiles[0].text.replaceAll('</script>','<\\/script>'))
 .replace('<header>','<!--'+read('../research/Three-LICENSE.txt')+read('tools/package/LICENSE')+'--><script type="application/json" id="parts">'+read('cache/twins.json')+'</script><header>')
 .replace(/<p><a href="六图核对[\s\S]*?<\/details>/,'<div class="toggles"><label><input type="checkbox" checked id="walls"> 西苑推测窗墙</label><label><input type="checkbox" checked id="detail"> 精细树木与倒影</label></div><details><summary>模型范围与精度</summary><p>参考青岛农业大学航拍、校图和图书馆官网照片。窗墙构造、题字字形、台阶数量、树种与旗台位置为推估。树列为夏季示意，车辆与临时横幅省略。两翼窗格按外观推定，西苑楼体依据公开校图和 Esri 影像，屋顶排架和院落为近似，开关可隐藏西苑推测的窗墙、雨篷和入口。餐厅南侧按校图保留文体中心，和影像不一致。参考照片固定，独立于三维镜头。旧版 16 处同源影像的平面差为 2.0 至 16.1 米，中位数 5.4 米，不能用于评估新立面误差。材质来自 Poly Haven（CC0），枝叶来自 EZ Tree（MIT）。底图 © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>。</p></details><p style="font-size:13px"><a href="青农大-轻量浏览.html">原轻量版</a>　<a id="render" href="renders/twins-16.jpg" target="_blank">看 Blender 渲染 ↗</a></p>')
 .replace('</style>','.toggles{display:flex;gap:8px 18px;flex-wrap:wrap;font-size:13px;margin:8px 0 15px}label{cursor:pointer;display:flex;gap:4px;align-items:center}input{accent-color:#164a3d}aside{font-size:14px}#note{line-height:1.76}nav{gap:5px}button{font-size:13px;padding:5px 10px}figure{margin-top:12px}img{max-height:32vh}h2{font-size:22px}#hint{font-size:12px}#view{background:linear-gradient(#70a3cc,#e0e8e9 65%)}@media(max-width:850px){aside{padding:12px 15px}nav{gap:4px}button{padding:4px 9px}}</style>')
 .replace('左键旋转　右键平移　滚轮缩放','拖动旋转　右键平移　滚轮缩放')
fs.writeFileSync('青农大-两苑细化.html',html)
console.log('bytes',Buffer.byteLength(html))


