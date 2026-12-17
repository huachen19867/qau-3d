// Interactive atlas and evidence viewer. The geometry renderer is shared with twins.mjs.
const data=JSON.parse($('data').textContent)
$('data').textContent=''
const qau='青岛农业大学 · 校园风景'
const imagery='Esri · World Imagery'
const shot=(n,l,file,note,eye,at,fov)=>[n,l,file+'.jpg',file.startsWith('scenes')?qau:imagery,data.urls[file]||school,note,eye,at,fov]
places[6][4]=places[7][4]=places[8][4]=data.urls.west
places[16][4]=data.urls.south
places[6][6]=[243,214,1392];places[6][7]=[68,0,1126]
places[6][8]=46
places[9][6]=[635,2300,1135];places[9][8]=40
places[12][6]=[838,37,1030];places[12][7]=[838,4,812];places[12][8]=29
places[12][5]='从南侧看，左侧有顶棚的主看台、右侧露天看台与入口双柱可对照校方照片。座位排数、配色、灯架和栏杆为近似。'
places.push(
 shot('文经楼','文经楼与文化广场','scenes4','自西向东，左边是美术馆的三组展厅，中间是四柱门廊，右侧是学术会馆。可对照屋顶四处玻璃采光构件和前排遮阳格栅。',[1099,17,1326],[1265,10,1325],42),
 shot('美术馆','美术馆西北角','scenes9','沿文昌东路看西北角。对照白色展厅、窄高窗、转角蓝玻璃与陶红色格栅。题字按近似字体重建，树位和背面为推演。',[1206,5.8,1219],[1245,10.3,1272],40),
 shot('学术会馆','学术会馆西侧','scenes4','照片右侧为学术会馆，长排竖向遮阳板分布在连续玻璃墙前。入口标牌、局部分格与屋面高度为推演。',[1210,12,1321],[1244,7.8,1366],37),
 shot('文化广场','文经楼与两馆屋顶','gallery','俯看三组教室、两个内院和中央玻璃天井。屋面按影像作近似，构件材质及用途并未逐处确认。',[1132,151,1445],[1284,1,1320],39),
 shot('公寓区','东苑学生公寓','north','校图标注 1 至 21 号公寓。可以对照北侧斜排楼、东西向楼群和两座餐厅。20、21 号按校图保留，影像中难以确认。',[1138,590,831],[1138,0,647],47),
 shot('怡馨路','怡馨路两侧','north','博爱餐厅西侧是怡馨路，路南连向湖区。公寓楼层、阳台、树木与门窗参考片区远景推估，楼间小径为示意。',[1102,68,855],[1114,3,715],46),
 shot('公寓近景','东苑 3 号公寓','scenes5','校方照片从湖对岸远眺宿舍区，能够判断大致色调，无法确认单栋阳台、窗型或空调布置。此处显示按校图定位的近景推演。',[1073,14,877],[1043,11,841],40),
 shot('两座餐厅','博爱餐厅与海都餐厅','north','向北看，左边是有内院的博爱餐厅，右边是带圆形突出部的海都餐厅。入口、采光顶与屋面设备为影像解读。',[1213,117,764],[1210,4,655],54),
 shot('化学楼','虹子河畔的化学楼','scenes13','对照红色端墙、白色分层窗带、屋面挑檐和河岸。拍摄方位为近似，侧墙、树木与窗数有推演。',[539,10,1496],[463,10,1398],36),
 shot('工程楼','工程楼与球场','agronomy','影像可辨识多翼楼体和北侧球场。外立面依同类科研楼推估，未核实入口位置、设备与窗格。',[1176,64,1206],[1282,6,1142],37),
 shot('文苑桥','文苑桥与生物楼','scenes12','校方近景可见双道石栏、方形望柱、缓拱和铺地。桥的坡度与桥头景观均为近似。',[661.3,2.65,1116.6],[677,3.66,1144],36),
 shot('科技楼','科技楼与信息楼','research','影像下方为科技楼，南侧信息楼只露出一部分。屋面与内院采用底图轮廓，窗墙和设备为推演。',[595,102,1340],[469,7,1214],48),
 shot('游园','西苑游园与下沉广场','west','游园、办公楼前自行车停放区和下沉广场沿用校图，与本张影像存在差异。使用「校区总览」可以查看学校原图。',[179,49,1190],[115,2,1118],47),
 shot('看台','体育场看台与跑道','sport','影像可见西看台顶棚、环形跑道及两侧球场。操场颜色随季节而异。',[927,163,1041],[835,0,798],41))
places[10][6]=[1004,4.7,1097];places[10][7]=[1060,3.2,1141];places[10][8]=25
const menus=[['校区总览',[9,4,5]],['南门中轴',[14,15,16,0,1,2,3]],['文化广场',[17,18,19,20]],['湖畔与桥',[10,11,27,13]],['教学科研',[25,26,28]],['东苑生活',[21,22,23,24]],['运动场',[12,30]],['西苑',[6,7,8,29]]]
const sequence=menus.flatMap(m=>m[1]),frames=[13,17,16,10,11,19,36,14,15,1,37,8,31,22,20,21,38,23,24,25,34,35,26,27,28,29,30,32,33,39,5]
let viewingStill=false,failed=false,custom=null,displayed,category=0
const pad=i=>String(i).padStart(2,'0')
function btn(parent,name,fn){
 const el=document.createElement('button');el.textContent=name;el.onclick=fn;$(parent).append(el);return el
}
function jump(i,b=null){
 custom=b;selected=i
 const [n,label,file,by,url,note,eye,target,fov]=places[i]
 const name=b?.name||label
 displayed={eye,target,fov:fov||40}
 if(b){
  const xs=b.p.map(p=>p[0]),zs=b.p.map(p=>p[1])
  const w=Math.max(...xs)-Math.min(...xs),d=Math.max(...zs)-Math.min(...zs),r=Math.max(32,w,d)
  const x=Math.min(...xs)+w/2,z=Math.min(...zs)+d/2,h=b.level*b.floors
  displayed={eye:[x+r*.61,h+r*.81,z+r*.96],target:[x,h*.48,z],fov:43}
 }
 category=menus.findIndex(m=>m[1].includes(i))
 Array.from($('groups').children).forEach((el,k)=>{el.classList.toggle('active',k===category);if(k===category&&innerWidth<=820)$('groups').scrollLeft=el.offsetLeft-innerWidth/2+el.offsetWidth/2})
 const [topic,list]=menus[category]
 $('sectionTitle').textContent=topic;$('count').textContent=list.length+' 个视角'
 $('nav').replaceChildren()
 for(const id of list)btn('nav',places[id][0],()=>jump(id)).classList.toggle('active',i===id&&!b)
 $('photo').alt=label;$('photo').src=data.images[file]
 $('by').textContent=by;$('place').textContent=name;$('source').href=url
 $('here').textContent=b?name:n;$('number').textContent=b?'定位':pad(sequence.indexOf(i)+1)+' / '+sequence.length
 $('note').textContent=b?'已定位到所选楼体。右侧资料用于片区核对，立面细部与楼高为估算。'+(i===6||i===21?note:''):note
 const status=b?'校图定位 · 片区参考':i===9?'校方平面图':category===7?'校图与影像有差异':i===23?'区域远景 · 近景推演':by.includes('Esri')?'俯视影像 · 立面推演':'校方实拍参考'
 $('tag').textContent=status
 if(viewingStill&&custom&&!failed)toggleStill(false)
 if(viewingStill)showStill()
 if(controls)reset()
}
function reset(){
 if(!controls||!displayed)return
 const {eye,target,fov}=displayed
 camera.fov=fov;controls.maxPolarAngle=Math.PI*.79;controls.target.set(...target)
 const aspect=camera.aspect
 const fit=Math.max(1,(selected===17?1.53:1.39)/aspect)
 camera.fov=Math.min(94,Math.atan(Math.tan(fov*Math.PI/360)*fit)*360/Math.PI)
 camera.position.set(...eye)
 controls.update();draw()
}
function showStill(){
 $('still').src=data.renders[frames[selected]]
 $('here').textContent='成图 · '+places[selected][0]
}
function toggleStill(yes){
 viewingStill=yes;$('still').hidden=!yes;$('view').style.visibility=yes?'hidden':''
 $('quality').textContent=yes?'回到三维':'看成图';$('hint').hidden=yes
 $('quality').hidden=failed;$('reset').hidden=yes
 for(const id of ['walls','detail'])$(id).disabled=yes
 if(yes)showStill()
 else{$('here').textContent=custom?.name||places[selected][0];if(controls)draw()}
}
menus.forEach(([t,list],k)=>{const b=btn('groups',t,()=>jump(list[0]));b.innerHTML='<small>'+pad(k+1)+'</small>'+t})
function advance(d){jump(sequence[(sequence.indexOf(selected)+sequence.length+d)%sequence.length])}
$('prev').onclick=()=>advance(-1);$('next').onclick=()=>advance(1);$('quality').onclick=()=>toggleStill(!viewingStill)
$('walls').onchange=$('detail').onchange=()=>{shadowKey='';if(controls)draw()}
$('reset').onclick=reset
$('hide').onclick=()=>{$('hide').textContent=$('main').classList.toggle('wide')?'展开对照':'收起对照';if(controls)resize()}
$('expand').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{$('hide').click()}}
document.onfullscreenchange=()=>{$('expand').textContent=document.fullscreenElement?'退出全屏':'全屏'}
document.querySelectorAll('dialog').forEach(d=>{d.querySelector('.close').onclick=()=>d.close();d.addEventListener('click',e=>{if(e.target===d&&e.offsetX<0)d.close()})})
$('info').onclick=()=>$('about').showModal()
function compare(both){
 $('which').textContent=$('place').textContent;$('pair').classList.toggle('single',!both);$('right').hidden=!both
 $('imageA').src=$('photo').src;$('sourceA').textContent=$('by').textContent
 if(both){
  if(!viewingStill&&controls){
   renderer.render(scene,camera)
   $('imageB').src=canvas.toDataURL('image/jpeg',.94);$('sourceB').textContent='三维模型 · 当前视角'
  }else{$('imageB').src=data.renders[frames[selected]];$('sourceB').textContent='Blender 成图 · 片区固定机位'}
 }
 $('explain').textContent=$('note').textContent+' 参考图和模型没有做像素配准。';$('viewer').showModal()
}
$('enlarge').onclick=()=>compare(false);$('comparison').onclick=()=>compare(true)
function fallback(e){
 failed=true;toggleStill(true);$('loading').hidden=true;$('err').hidden=false;$('err').textContent='三维图形不可用，已切换到离线成图，可继续切换片区。';$('map').hidden=true;$('hint').hidden=true;console.warn(e)
}
canvas.addEventListener('webglcontextlost',()=>fallback('WebGL context lost'))
const dots=data.blocks
function locationId(b){
 const [x,z]=b.p[0],n=b.name
 if(x<325)return 6
 if(n.includes('公寓'))return 21
 if(n.includes('餐厅'))return 24
 if(n.includes('文经'))return 20
 if(n.includes('美术'))return 18
 if(n.includes('会馆'))return 19
 if(n.includes('工程'))return 26
 if(n.includes('化学'))return 25
 if(n.includes('生物')||n.includes('教学'))return 4
 if(z<920)return 21
 return 28
}
function focusOn(i){
 const b=dots[i];$('atlas').close();$('map').blur()
 if(b.id!=null)jump(b.id);else jump(locationId(b),b)
}
$('plan').innerHTML='<path d="M-62 985H196L298 1035 72 1255 -70 1370Z M365 1082L1216 339 1356 519V1467H865V1695H805V1467H365Z" fill="#d2dec3"/><polygon style="pointer-events:none;fill:#85b8be" points="'+data.lake.map(x=>x.join(',')).join(' ')+'"/><path d="M368 1454L1354 1443" stroke="#85b8be" stroke-width="21"/><path stroke="#fffefa" stroke-width="12" fill="none" d="M42 992V1150L65 1187L10 1260M-49 1187H124L300 1047M42 1056H204L300 1047M121 995V1183M42 1112H121M370 1235H1350M370 1340H1345M403 1081H635L725 1011L950 870L1322 858M532 1081V1432M649 1141V1433M1121 1141V1433M1215 852V1433M825 1270V1668M844 1270V1668M998 596V880M1101 550V868M1211 531V851M1004 698H1213M1004 752H1213M1004 806H1213M1006 645H1104"/><ellipse cx="838" cy="811" rx="60" ry="103" fill="#cf9374"/>'+dots.map((b,i)=>'<polygon data-i="'+i+'" points="'+b.p.map(p=>p.join(',')).join(' ')+'"><title>'+b.name+'</title></polygon>').join('')+[[14,966,'西苑'],[995,392,'东苑公寓'],[647,781,'体育场'],[770,1090,'虹子湖'],[798,1385,'虹子广场'],[1210,1441,'文经楼'],[794,1730,'南门'],[40,400,'北 ↑']].map(([x,z,t])=>'<text x="'+x+'" y="'+z+'">'+t+'</text>').join('')
$('plan').onclick=e=>{if(e.target.dataset.i)focusOn(+e.target.dataset.i)}
function filter(){
 const str=s=>s.replace(/\s|号|学生|#|·/g,'').replaceAll('宿舍','公寓').replace(/公寓(\d+)/,'$1公寓').toUpperCase()
 const q=str($('search').value)
 $('matches').replaceChildren()
 dots.forEach((b,i)=>{
  const poly=$('plan').querySelector('[data-i="'+i+'"]')
  const hit=str(b.name).includes(q)
  poly.classList.toggle('hot',!!q&&hit)
  if(!hit)return
  const el=btn('matches',b.name,()=>focusOn(i))
  el.onmouseenter=()=>poly.classList.add('hot');el.onmouseleave=()=>poly.classList.toggle('hot',!!q)
 })
 if(!$('matches').childElementCount)$('matches').textContent='没有找到相符的地点'
 $('matches').scrollTop=0
}
$('search').oninput=filter
$('search').onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing){e.preventDefault();e.stopPropagation();$('matches').querySelector('button')?.click()}}
$('map').onclick=()=>{$('search').value='';filter();$('atlas').showModal();if(innerWidth>820)$('search').focus()}
document.addEventListener('keydown',e=>{
 if(document.querySelector('dialog[open]')||e.altKey||e.ctrlKey||e.metaKey)return
 if(e.key==='ArrowLeft')advance(-1)
 if(e.key==='ArrowRight')advance(1)
 if(!failed&&e.key.toLowerCase()==='m')$('map').click()
 if(!failed&&e.key.toLowerCase()==='r')reset()
})
jump(17)




