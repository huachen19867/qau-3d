import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
const $=x=>document.getElementById(x), base='https://www.qau.edu.cn/content/xiaoyuanfengg/'
const school=base+'4474277cc06c4458a1528c57af8a6a0e',aerial=base+'85364a052b46436a96ef9097a5915af6'
const views=[
 ['东苑','南门与教学区','drone2.jpg','学校航拍 · 2016',aerial,'从校南往北看，中间是办公楼与图书馆，西侧是生物楼，东侧是多翼教学楼。上一版广场两侧成排的粉黄花树是我加的，这里已移除。',[835,286,1820],[835,4,1263]],
 ['西苑','西苑公寓与餐厅','west.jpg','Esri 影像 · 局部放大','https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer','截图第 17、30 张的窗墙、阳台和道路花树缺乏实拍支持。这里保留三组折形公寓和餐厅体块。餐厅南边的影像与校图不一致，模型按校图保留了文体中心和下沉广场。',[92,675,1270],[90,0,1200]],
 ['两苑','城阳校区全景','../../research/campus.jpg','青农大 · 校方平面图','https://www.qau.edu.cn/channel/xiaoyuanditu','西苑位于图左，东苑在图右。校图对两苑使用不同的图示比例，三维场景按局部米制坐标放置。选取地点可直接查看对应资料。',[628,2110,1864],[628,0,1040]],
 ['图书馆','图书馆与办公楼','library-0.jpg','学校图书馆 · 2025','https://lib.qau.edu.cn/content/gsgy/40489e78ce0e4c5cb172be87c7707231','截图第 10 张的双塔冠与入口参考这张照片。上部是办公楼，下部是图书馆。塔冠顶按公开地图的 70 米标注推定，未实测。',[835,8,1355],[835,30,1231]],
 ['毓秀桥','虹子湖东南侧','spring3.jpg','学校《农大花语》 · 2016',base+'a59de4a87a0843a68023ace735a46ef4','学校照片能看到圆拱和水中倒影。第 12 张中桥洞正对亭子的构图未核实，石栏、拱高和水岸是近似造型。第 16 张的黑天鹅与睡莲没有实景依据。',[982,8,1072],[1035,8,1141]],
 ['知音广场','知音广场与怡心亭','drone6.jpg','学校航拍 · 2016',aerial,'第 21 张借鉴了航拍里的圆形广场、花架、临水四角亭和栈桥。樱花、花池细部与假山石块的布置不代表现场现状。',[948,60,1115],[1001,0,1020]],
 ['体育场','体育场南入口','scenes1.jpg','学校《农大校园风景》 · 2017',school,'从南侧看西侧有顶棚的主看台和东侧露天看台。场地与席位做了简化，照片里的校外住宅没有加入。',[838,78,1055],[838,0,810]],
 ['教学楼','教学楼与湖岸','scenes8.jpg','学校《农大校园风景》 · 2017',school,'看湖对岸几栋教学楼的位置与主楼的相对关系。简版以平面、层数和窗带表示体量，照片中的实际外墙、设备和植被没有逐处还原。',[1011,27,1026],[924,13,1212]],
 ['南门','南门与虹子广场','scenes7.jpg','学校《农大校园风景》 · 2017',school,'照片能确认校名石、花坛及后方主楼的相对位置。简版保留校名石与中轴道路，省略了没有核对的绿篱造型。',[833,17,1576],[834,3,1500]]
]
let renderer,camera,controls,scene,full,quick,selected=0,drag=false,queued=0
function choose(i){
 selected=i
 let [n,label,file,by,url,note,eye,target]=views[i]
 $('photo').alt=label+' · 公开资料';$('photo').src=$('link').href='refs/'+file
 $('by').textContent=by;$('place').textContent=label;$('source').href=url;$('note').textContent=note
 Array.from($('nav').children).forEach((e,j)=>e.classList.toggle('active',j===i))
 if(!renderer||!controls)return
 $('tag').textContent='三维示意　/　'+n
 const factor=Math.max(1,1.32/camera.aspect)
 controls.target.set(...target);camera.position.set(...eye).sub(controls.target).multiplyScalar(factor).add(controls.target)
 controls.update();draw()
}
views.forEach(([n],i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>choose(i);$('nav').append(b)})
$('reset').onclick=()=>choose(selected);choose(0)
function draw(){
 if(queued)return
 queued=requestAnimationFrame(()=>{
  queued=0
  const dist=camera.position.distanceTo(controls.target),far=dist>135
  camera.near=Math.max(.2,dist*.014);camera.updateProjectionMatrix()
  full.visible=!drag||!far;quick.visible=!full.visible
  renderer.render(scene,camera)
 })
}
function resize(){
 const c=$('view'),w=c.clientWidth,h=c.clientHeight
 renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();draw()
}
async function init(){
 const b64=$('mesh').textContent
 const bytes=Uint8Array.from(atob(b64),x=>x.charCodeAt(0))
 const data=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 const ar=new Int16Array(data),col=new Uint8Array(data),nt=ar.length/11
 const points=new Float32Array(nt*9),cs=new Uint8Array(nt*9),small=[]
 const lut=Array.from({length:256},(_,i)=>Math.round(255*Math.pow(i/255,2.2)))
 for(let j=0;j<nt;j++){
  const a=11*j,q=a*2+18,t=9*j
  for(let k=0;k<9;k+=3){
   points[t+k]=ar[a+k]/36+625;points[t+k+1]=ar[a+k+1]/200;points[t+k+2]=1000+ar[a+k+2]/36
   for(let z=0;z<3;z++)cs[t+k+z]=lut[col[q+z]]
  }
  const dx=points[t+3]-points[t],dy=points[t+4]-points[t+1],dz=points[t+5]-points[t+2]
  const ex=points[t+6]-points[t],ey=points[t+7]-points[t+1],ez=points[t+8]-points[t+2]
  const area=(dy*ez-dz*ey)**2+(dz*ex-dx*ez)**2+(dx*ey-dy*ex)**2
  if(area>6||col[q+3]===0)small.push(3*j,3*j+1,3*j+2)
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.BufferAttribute(points,3));geo.setAttribute('color',new T.BufferAttribute(cs,3,true));geo.computeVertexNormals()
 const fast=new T.BufferGeometry();for(let k of ['position','normal','color'])fast.setAttribute(k,geo.getAttribute(k));fast.setIndex(small)
 scene=new T.Scene();scene.background=new T.Color(0xe6e7dc)
 renderer=new T.WebGLRenderer({canvas:$('view'),antialias:true,alpha:false,powerPreference:'high-performance'})
 renderer.setPixelRatio(Math.min(1.3,devicePixelRatio))
 renderer.shadowMap.enabled=true;renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true;renderer.shadowMap.type=T.PCFShadowMap
 const mat=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
 full=new T.Mesh(geo,mat);full.castShadow=full.receiveShadow=true;quick=new T.Mesh(fast,mat);quick.visible=false
 scene.add(full,quick)
 const light=new T.DirectionalLight(0xfff4dc,2.05)
 light.position.set(-520,1380,1720);light.target.position.set(630,0,1020)
 light.castShadow=true;light.shadow.mapSize.set(2048,2048)
 Object.assign(light.shadow.camera,{left:-1040,right:1040,top:1040,bottom:-1040,near:1,far:3850});light.shadow.camera.updateProjectionMatrix()
 light.shadow.normalBias=.85;light.shadow.bias=-.00057
 scene.add(light,light.target,new T.HemisphereLight(0xf7fbff,0xcbd2c7,1.99))
 camera=new T.PerspectiveCamera(40,1,.5,12000)
 controls=new OrbitControls(camera,$('view'));controls.maxPolarAngle=Math.PI*.491;controls.minDistance=8;controls.maxDistance=6200;controls.screenSpacePanning=false
 controls.addEventListener('change',draw)
 controls.addEventListener('start',()=>{drag=true})
 controls.addEventListener('end',()=>{drag=false;draw()})
 window.addEventListener('resize',resize);resize();choose(selected)
 $('view').dataset.tris=nt;$('view').dataset.moving=small.length/3
 console.log('mesh',nt,'moving',small.length/3)
}
init().catch(e=>{$('err').hidden=false;$('err').textContent='此浏览器无法加载三维视图。请用新版 Edge 或 Chrome 打开，也可以直接查看旁边的照片。';$('tag').textContent='三维未加载';console.error(e)})

