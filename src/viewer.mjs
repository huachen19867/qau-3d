import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
import {lakeSurface} from './water.mjs'
import {createCampus} from './model.mjs'
const $=id=>document.getElementById(id)
const vec=(...v)=>new T.Vector3(...v)
const world=$('world'),scene=new T.Scene(),camera=new T.PerspectiveCamera(32,1,1,6500)
let renderer
try{renderer=new T.WebGLRenderer({canvas:world,antialias:true,powerPreference:'high-performance'})}
catch(err){$('status').textContent='此设备未启用 WebGL 2，请开启浏览器硬件加速，或用三维软件打开同目录 GLB。';throw err}
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap
renderer.shadowMap.autoUpdate=false
const model=createCampus()
scene.add(model.scene)
const reflection=lakeSurface(model.lake);scene.add(reflection)
const controls=new OrbitControls(camera,world)
controls.minDistance=15;controls.maxDistance=5300;controls.minPolarAngle=.012;controls.maxPolarAngle=Math.PI*.547
controls.screenSpacePanning=false
controls.zoomToCursor=true;controls.zoomSpeed=1.2
const sun=new T.DirectionalLight(0xffedd0,2.32),hemi=new T.HemisphereLight(0xe5f4ff,0xffe4ce,1.82)
sun.castShadow=true
sun.shadow.mapSize.setScalar(Math.min(4096,renderer.capabilities.maxTextureSize))
sun.shadow.bias=-.00018;sun.shadow.normalBias=.22
scene.add(sun,hemi,sun.target)
const field=document.createElement('canvas')
field.width=field.height=3072
const ctx=field.getContext('2d')
ctx.scale(2,2);ctx.translate(155,-250)
function polygon(p){
 ctx.beginPath()
 for(let [x,z] of p)ctx.lineTo(x,z)
 ctx.closePath()
}
function drawAO(){
 ctx.fillStyle='white';ctx.fillRect(-155,250,1536,1536)
 for(let [x,z,r] of model.shade){
  if(r){
   let g=ctx.createRadialGradient(x,z,0,x,z,r*1.48)
   g.addColorStop(0,'#142c28a8');g.addColorStop(.5,'#22413648');g.addColorStop(1,'#44573e00')
   ctx.fillStyle=g;ctx.fillRect(x-r*1.5,z-r*1.5,r*3,r*3)
  }else{
   polygon(x);ctx.fillStyle='#183639';ctx.shadowColor='rgba(23,42,41,'+z+')'
   ctx.shadowBlur=24;ctx.fill();ctx.shadowBlur=6;ctx.fill();ctx.shadowBlur=0
  }
 }
}
drawAO()
const tex=new T.CanvasTexture(field)
tex.flipY=false;tex.anisotropy=4
for(let m of model.scene.children)if(m.userData.ground){
 m.material=m.material.clone()
 const a=m.geometry.attributes.position,uv=new Float32Array(a.count*2)
 for(let i=0;i<a.count;i++){uv[i*2]=(a.getX(i)+155)/1536;uv[i*2+1]=(a.getZ(i)-250)/1536}
 m.geometry.setAttribute('uv',new T.BufferAttribute(uv,2))
 m.material.map=tex
}
const paper=document.createElement('canvas');paper.width=paper.height=2048
const pc=paper.getContext('2d')
pc.translate(384,0)
pc.fillStyle='#f2f3ec';pc.fillRect(-384,0,2048,2048)
pc.fillStyle='#63746a';pc.shadowColor='#314c4766';pc.shadowBlur=32;pc.shadowOffsetX=7;pc.shadowOffsetY=18
pc.beginPath()
for(let [x,z] of model.rimForShade)pc.lineTo(x,z)
pc.closePath();pc.fill()
const pt=new T.CanvasTexture(paper);pt.colorSpace=T.SRGBColorSpace
const floor=new T.Mesh(new T.PlaneGeometry(2048,2048),new T.MeshBasicMaterial({map:pt}))
floor.rotation.x=-Math.PI/2;floor.position.set(640,-19.2,1024);scene.add(floor)
const apron=new T.Mesh(new T.PlaneGeometry(15000,15000),new T.MeshBasicMaterial({color:0xf2f3ec}))
apron.rotation.x=-Math.PI/2;apron.position.y=-19.42;scene.add(apron)
scene.fog=new T.Fog(0xeaf2f1,2000,3600)
const sky=document.createElement('canvas');sky.width=4;sky.height=512
const skytex=new T.CanvasTexture(sky);skytex.colorSpace=T.SRGBColorSpace;scene.background=skytex
let evening=false
function light(){
 const c=sky.getContext('2d'),g=c.createLinearGradient(0,0,0,512)
 g.addColorStop(0,evening?'#97a9c7':'#80bee1');g.addColorStop(.47,evening?'#ffdab5':'#eff7f4');g.addColorStop(1,'#f7f5e9');c.fillStyle=g;c.fillRect(0,0,4,512);skytex.needsUpdate=true
 sun.color.set(evening?0xffad66:0xffeed3);sun.intensity=evening?3.85:2.19
 hemi.intensity=evening?1.31:1.92;hemi.color.set(evening?0xc5d4ff:0xe4f1ff)
 scene.fog.color.set(evening?0xffe6ce:0xe6f0ef)
 for(let m of [floor,apron])m.material.color.set(m===floor?(evening?0xffeddb:0xffffff):(evening?0xf2dfc9:0xf2f3ec))
 shadow(true)
}
let lastR,lastFocus=vec()
function shadow(force=false){
 let r=controls.getDistance()<340?292:1100
 let f=r>500?vec(650,0,1030):controls.target
 if(!force&&r===lastR&&lastFocus.distanceTo(f)<92)return
 lastFocus.copy(f);lastR=r
 sun.position.copy(f).add(evening?vec(-1420,585,640):vec(-920,1320,580))
 sun.target.position.copy(f)
 Object.assign(sun.shadow.camera,{left:-r,right:r,bottom:-r,top:r,near:20,far:3400})
 sun.shadow.camera.updateProjectionMatrix()
 renderer.shadowMap.needsUpdate=true
}
const views=[
 ['全景',720,0,1222,1960,.42,.737],
 ['东苑',886,0,1042,1700,.34,.81],
 ['西苑',66,0,1192,725,.37,.79],
 ['虹子桥',834,28,1245,252,0,-.091],
 ['图书馆',834,27,1236,218,.46,.38],
 ['虹子湖',968,17,1113,325,2.78,.38],
 ['体育场',832,2,811,390,-.54,.65],
 ['生活区',1135,3,683,704,.55,.77],
 ['南门',833,18,1300,252,0,-.053]
]
const labels=[
 ['西苑公寓',-9,25,1101,2],['西苑餐厅',82,18,1019,2],['科技楼',465,31,1173,1],['图书馆',835,82,1226,4],
 ['虹子湖',1007,8,1090,5],['虹子桥',834,8,1454,3],['体育场',838,20,811,6],['东苑公寓',1082,35,665,7],['文经楼',1308,29,1332,1],['工程楼',1284,25,1147,1],['教学楼',997,28,1243,4],['生物楼',732,29,1240,4],['文体馆',654,26,945,6],['南门',832,6,1678,8],['海都餐厅',1278,24,653,7],['博爱餐厅',1148,20,665,7],['知音广场',1011,10,1004,5],['虹子广场',834,5,1360,3],['信息楼',461,25,1298,1],['化学楼',460,25,1385,1],['西苑文体中心',83,20,1082,2]
]
let flying=null,frame=0,index=0
const nav=document.querySelector('nav')
function button(parent,text,handler){
 let el=document.createElement('button')
 el.textContent=text;el.onclick=handler;parent.append(el);return el
}
views.forEach(([n],i)=>button(nav,n,()=>jump(i)))
for(let q of labels)q.push(button($('labels'),q[0],()=>jump(q[4])))
function layout(){
 let taken=[]
 for(let [,x,y,z,i,el] of labels){
  let v=vec(x,y,z).project(camera),a=(v.x+1)*innerWidth/2,b=(1-v.y)*innerHeight/2-16
  let show=v.z<1&&v.z>0&&a>50&&a<innerWidth-55&&b>85&&b<innerHeight-88&&!taken.some(([u,v])=>Math.abs(u-a)<96&&Math.abs(v-b)<44)
  el.style.display=show?'flex':'none'
  if(show){el.style.left=a+'px';el.style.top=b+'px';taken.push([a,b])}
 }
}
function request(){if(!frame)frame=requestAnimationFrame(draw)}
function draw(now){
 if(flying){
  const f=flying,u=Math.min(1,Math.max(0,(now-f.t)/1150)),k=u*u*(3-2*u)
  controls.target.lerpVectors(f.a,f.b,k)
  let s=new T.Spherical(T.MathUtils.lerp(f.start.radius,f.end.radius,k)+Math.sin(k*Math.PI)*f.arc,T.MathUtils.lerp(f.start.phi,f.end.phi,k),T.MathUtils.lerp(f.start.theta,f.end.theta,k))
  camera.position.setFromSpherical(s).add(controls.target);controls.update()
  if(u===1)flying=null
 }
 frame=0
 if(camera.position.y<2.8){camera.position.y=2.8;camera.lookAt(controls.target)}
 let dist=controls.getDistance()
 camera.near=Math.max(.16,dist*.003);camera.updateProjectionMatrix()
 scene.fog.near=dist*.86+120;scene.fog.far=dist*1.4+1250
 reflection.visible=dist<630&&controls.target.distanceTo(vec(1009,0,1097))<300
 shadow();renderer.render(scene,camera)
 $('status').hidden=true
 document.body.classList.toggle('near',dist<420)
 $('north').lastChild.style.transform='rotate('+controls.getAzimuthalAngle()+'rad)'
 if(!$('labels').hidden)layout()
 if(flying)request()
}
function aim(b,end,instant){
 const start=new T.Spherical().setFromVector3(camera.position.clone().sub(controls.target))
 end.theta=start.theta+Math.atan2(Math.sin(end.theta-start.theta),Math.cos(end.theta-start.theta))
 if(instant){
  flying=null;controls.target.copy(b);camera.position.setFromSpherical(end).add(b);controls.update()
 }else flying={t:performance.now(),a:controls.target.clone(),b,start,end,arc:controls.target.distanceTo(b)*.36}
 request()
}
function jump(i,instant=false){
 index=i
 let [n,x,y,z,r,t,h]=views[i]
 for(let b of nav.children)b.classList.toggle('on',b.textContent===n)
 nav.children[i].scrollIntoView({block:'nearest',inline:'nearest'})
 let fit=i===0?1.64:i===1?1.19:i===2?1.33:1
 if([3,8].includes(i)&&camera.aspect<1.23){
  const eye=y+r*Math.sin(h)
  const pull=i===8?Math.min(57,34*(1.23/camera.aspect-1)):0
  r+=pull;h=Math.asin((eye-y)/r)
  fit=0
 }
 aim(vec(x,y,z),new T.Spherical(r*Math.max(1,fit/camera.aspect),Math.PI/2-h,t),instant)
}
function resize(){
 camera.aspect=innerWidth/innerHeight
 renderer.setPixelRatio(Math.min(devicePixelRatio,1.7));renderer.setSize(innerWidth,innerHeight);request()
}
controls.addEventListener('change',request)
controls.addEventListener('start',()=>{flying=null})
$('in').onclick=()=>{camera.position.sub(controls.target).multiplyScalar(.74).add(controls.target);controls.update()}
$('out').onclick=()=>{camera.position.sub(controls.target).multiplyScalar(1.35).add(controls.target);controls.update()}
$('home').onclick=()=>jump(0)
$('pins').onclick=()=>{$('pins').classList.toggle('on');$('labels').hidden=!$('labels').hidden;request()}
$('sun').onclick=()=>{evening=!evening;$('sun').classList.toggle('on',evening);light();request()}
$('north').onclick=()=>aim(controls.target.clone(),new T.Spherical(controls.getDistance(),.02,0))
$('hide').onclick=()=>document.body.classList.add('clean')
world.onclick=()=>document.body.classList.remove('clean')
window.onkeydown=e=>{if(e.key==='Escape')document.body.classList.remove('clean');if(e.key==='Home')jump(0)}
world.ondblclick=e=>{
 const ray=new T.Raycaster()
 ray.setFromCamera(new T.Vector2(e.clientX/innerWidth*2-1,1-e.clientY/innerHeight*2),camera)
 const hit=ray.intersectObjects(model.scene.children,false)[0]
 if(hit)aim(hit.point,new T.Spherical(Math.max(30,controls.getDistance()*.47),controls.getPolarAngle(),controls.getAzimuthalAngle()))
}
window.onresize=resize;resize();jump(0,true);light()
if(location.hash.startsWith('#view=')){
 const i=Number(location.hash.slice(6))
 if(views[i]){jump(i,true);document.body.classList.add('clean')}
}

