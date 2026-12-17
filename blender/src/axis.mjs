import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
/* presets */
const lib=views[3][4]
const places=[
 ['中轴','图书馆与办公楼','library-0.jpg','图书馆官网 · 正面',lib,'从南侧略偏西看入口。双列塔冠、两侧凸窗、玻璃门和题字参考馆方照片。点「门厅」近看，点「东苑」核对航拍。',[812,40,1398],[835,29,1255],36],
 ['门厅','南入口与雨篷','library-6.jpg','图书馆官网 · 雪景',lib,'参考雪景照里的檐板、棕色门柱、横竖分格及玻璃门。门楣用近似楷体，门贴与告示仅表示形状。',[823,6.6,1294],[835,9.4,1265],31],
 ['正面','图书馆南立面','library-0.jpg','图书馆官网 · 正面',lib,'按照片重建双层凸窗、折返窗侧、三列竖窗和横窗分格，未加入节庆横幅。塔冠约 70 米，依据公开地图推定。',[835,2.3,1336],[835,28,1252],43],
 ['旗台','虹子广场升旗台','library-4.jpg','图书馆官网 · 广场',lib,'旗杆与石栏参考馆方近照。用航拍估计了旗台与台阶的距离，尺寸及栏板纹样没有测绘数据。',[834.6,2.8,1362],[835,12.4,1335],62],
 ['东苑','虹子广场与两翼','drone2.jpg','青岛农业大学 · 航拍',aerial,'从南向北看，左侧生物楼，右侧教学楼。按航拍近似取景，照片和模型的显示比例会随窗口宽度变化。',[839.12,161.125,1648.575],[846.86,14.77,1264],41.89],
 ['斜俯视','东苑教学区','library-8.jpg','图书馆官网 · 雪景航拍',lib,'参考雪景航拍核对平台纵深、台阶两侧的绿地和广场树列。树木以有叶季节示意。',[683,202,1610],[835,4,1255],44],
 ...[1,2,4,5,6,7,8].map(i=>views[i])]
places[6][5]='按校图与影像保留西苑公寓和餐厅轮廓。这一版的细化范围集中在东苑中轴。'
places[9][5]='圆形广场、花架与临水亭参考校方航拍，植被与假山为简化示意。'
places[11][5]='教学楼与生物楼新增分格窗和屋面檐口。窗数、窗型和背面细部按航拍推定。'
let renderer,camera,controls,scene,selected=0,drag=false,queued=0,trees=[],proxies=[],full,quick,timer
const canvas=$('view')
function choose(i){
 selected=i
 const [n,label,file,by,url,note,eye,target,fov]=places[i]
 $('photo').alt=label;$('photo').src=$('link').href='refs/'+file
 $('by').textContent=by;$('place').textContent=label;$('source').href=url;$('note').textContent=note
 Array.from($('nav').children).forEach((el,k)=>el.classList.toggle('active',k===i))
 if(!controls)return
 $('tag').textContent=(i<6?'精修':'校区示意')+'　/　'+n
 camera.fov=fov||40
 controls.maxPolarAngle=Math.PI*.79
 controls.target.set(...target)
 camera.position.set(...eye).sub(controls.target).multiplyScalar(Math.max(1,1.19/camera.aspect)).add(controls.target)
 controls.update();draw()
}
places.forEach(([n],i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>choose(i);$('nav').append(b)})
$('reset').onclick=()=>choose(selected)
choose(0)
function draw(){
 if(queued)return
 queued=requestAnimationFrame(()=>{
  queued=0
  const dist=camera.position.distanceTo(controls.target)
  camera.near=Math.max(.10,dist*.015);camera.updateProjectionMatrix()
  const fast=drag&&dist>48
  for(const p of proxies)p.visible=drag||dist>=1180
  full.visible=!fast;quick.visible=fast
  for(const o of trees)o.visible=!drag&&dist<1180
  renderer.render(scene,camera)
 })
}
function resize(){
 const w=canvas.clientWidth,h=canvas.clientHeight
 renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();draw()
}
function finish(mat){
 mat.onBeforeCompile=s=>{
  s.vertexShader='attribute float finishId; varying float typ;varying vec3 wp;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    typ=finishId;
    vec4 obj=vec4(position,1.);
    #ifdef USE_INSTANCING
     obj=instanceMatrix*obj;
    #endif
    wp=(modelMatrix*obj).xyz;`)
  s.fragmentShader=`varying float typ;varying vec3 wp;
   float grain(vec2 p){
    vec3 a=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);
   }
   float valueN(vec2 p){
    vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
    return mix(mix(grain(i),grain(i+vec2(1,0)),f.x),mix(grain(i+vec2(0,1)),grain(i+1.),f.x),f.y);
   }
   float joints(vec2 p,float t){
    vec2 w=max(fwidth(p),vec2(.0001));
    vec2 a=(.5-abs(fract(p)-.5))/w;
    vec2 d=(1.-smoothstep(vec2(0.),vec2(1.),a-t/w))*min(vec2(1.),t*5./w);
    return max(d.x,d.y);
   }
  `+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
   vec2 uvp=wp.xz-vec2(835.,1300.);
   float noiseF=grain(gl_FragCoord.xy);
   float mid=valueN(uvp*1.9+wp.y*.41);
   if(typ>1.5&&typ<5.5){
    vec2 q=typ<2.5?uvp:vec2(uvp.x+uvp.y,wp.y);
    if(typ<2.5)q/=vec2(1.2,.74);
    else if(typ<3.5){q/=vec2(.24,.073);q.x+=.5*mod(floor(q.y),2.);}
    else if(typ<4.5)q/=vec2(1.04,.62);
    else q=vec2(uvp.x/1.9,uvp.y/.84);
    float grout=joints(q,typ>2.5&&typ<3.5?.043:.009);
    float fleck=(grain(floor(q))-.5)*(1.-smoothstep(.25,1.,length(fwidth(q))));
    diffuseColor.rgb*=1.+fleck*.12+(noiseF-.5)*.063+.094*(mid-.5)-grout*.33;
   }
   if(typ>5.5&&typ<7.5)diffuseColor.rgb*=.8+.25*mid+.18*(noiseF-.5)+.2*valueN(uvp*.23);
   if(typ>7.5)diffuseColor.rgb*=.8+.23*valueN(uvp*vec2(2.,11.));
   if(typ<5.5)diffuseColor.rgb*=.83+.17*smoothstep(.42,3.2,wp.y);
  `).replace('#include <opaque_fragment>',`
   if(typ>.5&&typ<1.5){
    vec3 v=normalize(cameraPosition-wp);
    vec3 n=inverseTransformDirection(normal,viewMatrix);
    float f=pow(1.-abs(dot(n,v)),3.);
    vec3 r=reflect(-v,n);
    vec3 tint=mix(vec3(.04,.058,.058),vec3(.19,.29,.39),smoothstep(-.05,.38,r.y));
    outgoingLight=outgoingLight*.74+tint*(.16+.5*f)+vec3(.015)*mid;
   }
   #include <opaque_fragment>`)
 }
 return mat
}
async function init(){
 const packed=Uint8Array.from(atob($('mesh').textContent),x=>x.charCodeAt(0))
 $('mesh').textContent=''
 const buf=await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 const ar=new Int16Array(buf),col=new Uint8Array(buf),parts=JSON.parse($('parts').textContent)
 const lut=Array.from({length:256},(_,i)=>Math.round(255*Math.pow(i/255,2.2)))
 scene=new T.Scene();scene.fog=new T.FogExp2(0xd9e3e8,.00067)
 const mat=finish(new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,shadowSide:T.BackSide}))
 const flatMat=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
 let cursor=0
 function unpack(records,isTree){
  const nt=records.reduce((a,q)=>a+q[0],0)
  const points=new Float32Array(nt*9),cs=new Uint8Array(nt*9),ids=new Uint8Array(nt*3),small=[]
  let j=0
  for(const [count,g,origin,scale] of records){
   for(let z=0;z<count;z++,j++,cursor++){
    const a=11*cursor,q=a*2+18,t=9*j
    for(let k=0;k<9;k++){
     points[t+k]=ar[a+k]/scale+origin[k%3]
     cs[t+k]=lut[col[q+k%3]]
    }
    ids.fill(col[q+3],3*j,3*j+3)
    if(isTree)continue
    const dx=points[t+3]-points[t],dy=points[t+4]-points[t+1],dz=points[t+5]-points[t+2]
    const ex=points[t+6]-points[t],ey=points[t+7]-points[t+1],ez=points[t+8]-points[t+2]
    const area=(dy*ez-dz*ey)**2+(dz*ex-dx*ez)**2+(dx*ey-dy*ex)**2
    if(g===0||area>((g===8||g===1) ? .32 : 9))small.push(3*j,3*j+1,3*j+2)
   }
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.BufferAttribute(points,3));geo.setAttribute('color',new T.BufferAttribute(cs,3,true))
  geo.setAttribute('finishId',new T.BufferAttribute(ids,1));geo.computeVertexNormals()
  if(!isTree){
   const fast=new T.BufferGeometry()
   for(const k of ['position','normal','color'])fast.setAttribute(k,geo.getAttribute(k))
   fast.setIndex(small);quick=new T.Mesh(fast,flatMat);quick.visible=false;scene.add(quick)
   canvas.dataset.moving=small.length/3
  }
  return geo
 }
 full=new T.Mesh(unpack(parts.filter(a=>!a[4]),false),mat)
 full.castShadow=full.receiveShadow=true;scene.add(full)
 const dummy=new T.Object3D()
 for(const part of parts.filter(a=>a[4])){
  const instances=part[4],o=new T.InstancedMesh(unpack([part],true),mat,instances.length)
  instances.forEach(([x,y,z,k,t],j)=>{
   dummy.position.set(x,y,z);dummy.rotation.y=t;dummy.scale.setScalar(k);dummy.updateMatrix();o.setMatrixAt(j,dummy.matrix)
  })
  o.castShadow=o.receiveShadow=true;trees.push(o);scene.add(o)
  o.geometry.computeBoundingBox()
  const ext=o.geometry.boundingBox.getSize(new T.Vector3()).multiplyScalar(.5)
  const slim=ext.x<ext.y*.77
  const proxy=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),new T.MeshLambertMaterial({color:slim?0x45663d:0x688751}),instances.length)
  instances.forEach(([x,y,z,k,t],j)=>{
   dummy.position.set(x,y,z);dummy.rotation.y=t
   dummy.scale.copy(ext).multiplyScalar(k)
   dummy.updateMatrix();proxy.setMatrixAt(j,dummy.matrix)
  })
  proxies.push(proxy);scene.add(proxy)
 }
 if(cursor*22!==buf.byteLength)throw Error('mesh size mismatch')
 renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'high-performance'})
 renderer.setPixelRatio(Math.min(1.45,devicePixelRatio))
 renderer.shadowMap.enabled=true;renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true;renderer.shadowMap.type=T.PCFShadowMap
 const light=new T.DirectionalLight(0xffefd7,2.28)
 light.position.set(681,251,1468);light.target.position.set(835,0,1288)
 light.castShadow=true;light.shadow.mapSize.set(2048,2048)
 Object.assign(light.shadow.camera,{left:-212,right:212,top:204,bottom:-204,near:1,far:740});light.shadow.camera.updateProjectionMatrix()
 light.shadow.normalBias=.21;light.shadow.bias=-.00046;light.shadow.radius=1.18
 scene.add(light,light.target,new T.HemisphereLight(0xe0edff,0xd5c5b5,1.84))
 camera=new T.PerspectiveCamera(40,1,.3,10000)
 controls=new OrbitControls(camera,canvas);controls.maxPolarAngle=Math.PI*.79;controls.minDistance=2;controls.maxDistance=5600;controls.screenSpacePanning=true
 controls.addEventListener('change',()=>{
  const r=camera.position.distanceTo(controls.target)
  controls.maxPolarAngle=Math.min(Math.PI*.79,Math.acos(T.MathUtils.clamp((.85-controls.target.y)/r,-1,1)))
  if(camera.position.y<.85)camera.position.y=.85
  draw()
 })
 controls.addEventListener('start',()=>{clearTimeout(timer);drag=true})
 controls.addEventListener('end',()=>{clearTimeout(timer);timer=setTimeout(()=>{drag=false;draw()},120)})
 window.addEventListener('resize',resize);resize();choose(selected)
 canvas.dataset.tris=cursor
}
init().catch(e=>{$('err').hidden=false;$('err').textContent='三维加载失败，请使用新版 Edge 或 Chrome，或从原轻量版查看。';console.error(e)})



