import * as T from 'three'
import {OrbitControls} from 'three/examples/jsm/controls/OrbitControls.js'
/* presets */
const lib=views[3][4]
const places=[
 ['中轴','图书馆与办公楼','library-0.jpg','图书馆官网 · 正面',lib,'从南侧略偏西看入口。双列塔冠、两侧凸窗、玻璃门和题字参考馆方照片。点「门厅」近看，点「东苑」核对航拍。',[812,40,1398],[835,29,1255],36],
 ['门厅','南入口与雨篷','library-6.jpg','图书馆官网 · 雪景',lib,'参考雪景照里的檐板、棕色门柱、横竖分格及玻璃门。门楣用近似楷体，门贴与告示仅表示形状。',[819,5.5,1293],[835,10.1,1266],31],
 ['正面','图书馆南立面','library-0.jpg','图书馆官网 · 正面',lib,'按照片重建双层凸窗、折返窗侧、三列竖窗和横窗分格，未加入节庆横幅。塔冠约 70 米，依据公开地图推定。',[835,2.2,1322],[835,23.5,1254],50],
 ['旗台','虹子广场升旗台','library-4.jpg','图书馆官网 · 广场',lib,'旗杆与石栏参考馆方近照。用航拍估计了旗台与台阶的距离，尺寸及栏板纹样没有测绘数据。',[834.6,2.8,1362],[835,12.4,1335],62],
 ['东苑','虹子广场与两翼','drone2.jpg','青岛农业大学 · 航拍',aerial,'从南向北看，左侧生物楼，右侧教学楼。按航拍近似取景，照片和模型的显示比例会随窗口宽度变化。',[839.12,161.125,1648.575],[846.86,14.77,1264],41.89],
 ['斜俯视','东苑教学区','library-8.jpg','图书馆官网 · 雪景航拍',lib,'参考雪景航拍核对平台纵深、台阶两侧的绿地和广场树列。树木以有叶季节示意。',[683,202,1610],[835,4,1255],44],
 ...[1,2,4,5,6,7,8].map(i=>views[i])]
const west=places[6]
const westNote='屋顶深色排架参考俯视影像，具体用途未核实。窗墙和入口为推测，可用下方开关单独隐藏。'
places.splice(6,1,
 ['西苑','西苑生活区',...west.slice(2,5),'对照图左侧的三组折形公寓和右上方的餐厅。餐厅南侧沿用校图上的文体中心和下沉广场，与影像不一致。',[80,472,1349],[66,2,1135],45],
 ['内院','西苑公寓内院',...west.slice(2,5),westNote,[67,52,1133],[-2,7,1100],40],
 ['餐厅','西苑餐厅与公寓',...west.slice(2,5),westNote,[119,14,1060],[76,6,1036],40])
places[11][5]='圆形广场、花架与临水亭参考校方航拍，植被与假山为简化示意。'
places[13][5]='教学楼与生物楼新增分格窗和屋面檐口。窗数、窗型和背面细部按航拍推定。'


const southern=places[14]
places[14]=['南门','南门校名石与长花坛',...southern.slice(2,5),'用公开影像校正校名石位置，参照校方照片复原弧形花坛、长花带和两侧树列。花色和中央纹样是近似示意。',[832,18,1716],[833,5,1630],48]
places.push(['校名石','六块校名石与中轴','library-5.jpg','图书馆官网 · 南门',lib,'六块校名石沿用底稿字形，石材、绿篱和题字尺寸根据照片比例估计。',[832,5.8,1698],[834,17,1248],40],
 ['南门俯视','校名石与虹子桥','south.jpg','Esri · 南门局部',west[4],'南侧六块石碑的中心约在局部坐标南 1669 米。北端为五道桥面，花坛以校方照片的有叶季节表示。',[832,297,1601],[832,1,1572],48])
places[10][5]='校方照片可见单孔拱桥及水中倒影。桥栏、拱高、岸线和植物为近似造型，未对照实测。'
places[13][6]=[1053,5.1,1062];places[13][7]=[944,12,1213]
let renderer,camera,controls,scene,selected=14,drag=false,queued=0,trees=[],proxies=[],full,quick,timer
const canvas=$('view')
let westWall,light,flatMat,shadowKey='',mirror,backdrop
const tex={}, env={tile:{value:null},weather:{value:null},asphalt:{value:null},mirrorTex:{value:null},capture:{value:new T.Matrix4()},spec:{value:0}}
$('walls').onchange=()=>{shadowKey='';if(selected>=6&&selected<=8)$('tag').textContent=($('walls').checked?'西苑 · 窗墙推估':'西苑 · 轮廓')+'　/　'+places[selected][0];if(renderer)draw()}
$('detail').onchange=()=>{shadowKey='';if(renderer)draw()}
function choose(i){
 selected=i
 const [n,label,file,by,url,note,eye,target,fov]=places[i]
 $('photo').alt=label;$('photo').src=$('link').href='refs/'+file
 $('by').textContent=by;$('place').textContent=label;$('source').href=url;$('note').textContent=note
 Array.from($('nav').children).forEach((el,k)=>el.classList.toggle('active',k===i))
 if(!controls)return
 $('tag').textContent=(i<6?'东苑实拍参考':i<9?($('walls').checked?'西苑 · 窗墙推估':'西苑 · 轮廓'):i>=14?'南侧中轴':'校区示意')+'　/　'+n
 $('render').href='renders/twins-'+([19,17,16,16,19,19,18,14,15,0,0,0,0,22,20,21,20][i]||19)+'.jpg'
 $('render').hidden=i>8&&i<13
 camera.fov=fov||40
 controls.maxPolarAngle=Math.PI*.79
 controls.target.set(...target)
 camera.position.set(...eye).sub(controls.target).multiplyScalar(Math.max(1,1.19/camera.aspect)).add(controls.target)
 controls.update();draw()
}
places.forEach(([n],i)=>{const b=document.createElement('button');b.textContent=n;b.onclick=()=>choose(i);$('nav').append(b)})
$('reset').onclick=()=>choose(selected)
choose(14)
function draw(){
 if(queued)return
 queued=requestAnimationFrame(()=>{
  queued=0
  const dist=camera.position.distanceTo(controls.target)
  camera.near=Math.max(.10,dist*.015);camera.updateProjectionMatrix()
  const fast=drag&&dist>48
  const high=$('detail').checked
  westWall.visible=$('walls').checked
  for(const p of proxies)p.visible=drag||dist>=1180||!high
  full.visible=!fast;quick.visible=fast
  for(const o of trees)o.visible=!drag&&dist<1180&&high
  prepareView(dist,high)
  renderer.render(scene,camera)
 })
}
function resize(){
 const w=canvas.clientWidth,h=canvas.clientHeight
 renderer.setSize(w,h,false);camera.aspect=w/h;camera.updateProjectionMatrix();draw()
}
function finish(mat){
 mat.onBeforeCompile=s=>{
  Object.assign(s.uniforms,env)
  s.vertexShader='attribute float finishId; varying float typ;varying vec3 wp;\n'+s.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
    typ=finishId;
    vec4 obj=vec4(position,1.);
    #ifdef USE_INSTANCING
     obj=instanceMatrix*obj;
    #endif
    wp=(modelMatrix*obj).xyz;`)
  s.fragmentShader=`uniform sampler2D tile,weather,asphalt,mirrorTex;uniform mat4 capture;uniform float spec;varying float typ;varying vec3 wp;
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
   if(typ>7.5&&typ<8.5)diffuseColor.rgb*=.8+.23*valueN(uvp*vec2(2.,11.));
   if(typ>1.5&&typ<5.5){
    vec2 planar=typ<2.5?uvp:vec2(uvp.x+uvp.y*.73,wp.y);
    float v1=texture2D(tile,planar*.39).g-.44;
    float v2=texture2D(weather,planar*.089).g-.39;
    diffuseColor.rgb*=1.+(v1*1.05+v2*.71)*(typ>2.5&&typ<4.5?.44:.88);
   }
   if(typ>10.5)diffuseColor.rgb*=.44+texture2D(weather,uvp*.49).g*1.5+(noiseF-.5)*.48;
   if(typ>9.5&&typ<10.5)diffuseColor.rgb*=.33+1.43*texture2D(asphalt,uvp*.044).g;
   if(typ>6.5&&typ<7.5)diffuseColor.rgb*=.45+texture2D(weather,uvp*.155).g;
   if(typ>8.5&&typ<9.5)diffuseColor.rgb*=.72+.084*cos(wp.x*33.);
   if(typ<5.5)diffuseColor.rgb*=.83+.17*smoothstep(.42,3.2,wp.y);
  `).replace('#include <opaque_fragment>',`
   if((typ>.5&&typ<1.5)||(typ>8.5&&typ<9.5)){
    vec3 v=normalize(cameraPosition-wp);
    vec3 n=inverseTransformDirection(normal,viewMatrix);
    float f=pow(1.-abs(dot(n,v)),3.);
    vec3 r=reflect(-v,n);
    vec3 tint=mix(vec3(.04,.058,.058),vec3(.19,.29,.39),smoothstep(-.05,.38,r.y));
    vec3 glass=outgoingLight*(typ<2.?.66:.91)+tint*(.13+.42*f);
    if(spec>.1&&spec<1.5&&wp.z>1264.&&wp.z<1268.&&abs(wp.x-835.)<41.&&abs(n.z)>.9){
     vec4 p=capture*vec4(wp,1.);
     vec2 uv=p.xy/p.w*.5+.5;
     vec3 reflected=texture2D(mirrorTex,clamp(uv,0.,1.)).rgb;
     float mask=smoothstep(0.,.04,min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y)));
     glass+=reflected*(typ<2.?.145+.32*f:.053)*mask;
    }
    outgoingLight=glass;
   }
   if(typ>7.5&&typ<8.5&&spec>1.5){
     vec4 p=capture*vec4(wp,1.);
     vec2 uv=p.xy/p.w*.5+.5;
     float drift=valueN(uvp*vec2(.82,5.53))-.5;
     uv.y+=.017*drift+.006*(valueN(uvp*vec2(3.2,16.))-.5);
     uv.x+=.006*(valueN(uvp*.64)-.5);
     vec3 reflected=texture2D(mirrorTex,clamp(uv,0.,1.)).rgb;
     float fr=pow(1.-abs(normalize(cameraPosition-wp).y),3.);
     outgoingLight=mix(outgoingLight*vec3(.71,.93,.64),reflected*vec3(.65,.82,.64),.25+.52*fr)+.015*drift;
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
 scene=new T.Scene();scene.fog=new T.FogExp2(0xd9e3e8,.00082)
 const media=JSON.parse($('media').textContent),loader=new T.TextureLoader()
 $('media').textContent=''
 await Promise.all(Object.entries(media).map(async([id,url])=>{
  const t=await loader.loadAsync(url)
  if(id==='pine'||id==='oak')t.colorSpace=T.SRGBColorSpace
  else {t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4}
  tex[id]=t
 }))
 env.tile.value=tex.stone;env.weather.value=tex.wear;env.asphalt.value=tex.road
 const mat=finish(new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,shadowSide:T.BackSide}))
 flatMat=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide})
 let cursor=0
 function unpack(records,isTree){
  const nt=records.reduce((a,q)=>a+q[0],0)
  const uv=isTree?new Float32Array(nt*6):null,points=new Float32Array(nt*9),cs=new Uint8Array(nt*9),ids=new Uint8Array(nt*3),small=[]
  let j=0
  for(const [count,g,origin,scale] of records){
   for(let z=0;z<count;z++,j++,cursor++){
    const a=11*cursor,q=a*2+18,t=9*j
    for(let k=0;k<9;k++){
     points[t+k]=ar[a+k]/scale+origin[k%3]
     cs[t+k]=lut[col[q+k%3]]
    }
    ids.fill(col[q+3],3*j,3*j+3)
    if(g===13||g===14){
     for(let k=0;k<3;k++){
      const idx=col[q+k];uv[j*6+k*2]=idx===1||idx===2?1:0;uv[j*6+k*2+1]=idx>=2?1:0
     }
    }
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
  if(isTree)geo.setAttribute('uv',new T.BufferAttribute(uv,2))
  if(!isTree){
   const fast=new T.BufferGeometry()
   for(const k of ['position','normal','color'])fast.setAttribute(k,geo.getAttribute(k))
   fast.setIndex(small);quick=new T.Mesh(fast,flatMat);quick.visible=false;scene.add(quick)
   canvas.dataset.moving=small.length/3
  }
  return geo
 }
 const staticParts=parts.filter(a=>!a[4]),first=staticParts.findIndex(a=>a[1]===16),last=staticParts.findLastIndex(a=>a[1]===16)
 const prefix=staticParts.slice(0,first),suffix=staticParts.slice(last+1),westParts=staticParts.slice(first,last+1)
 const westStart=prefix.reduce((n,p)=>n+p[0],0),westEnd=westStart+westParts.reduce((n,p)=>n+p[0],0)
 const block=ar.slice(westStart*11,westEnd*11)
 ar.copyWithin(westStart*11,westEnd*11,staticParts.reduce((n,p)=>n+p[0],0)*11)
 ar.set(block,(westStart+suffix.reduce((n,p)=>n+p[0],0))*11)
 full=new T.Mesh(unpack([...prefix,...suffix],false),mat)
 westWall=new T.Mesh(unpack(westParts,true),mat);westWall.castShadow=westWall.receiveShadow=true;scene.add(westWall)
 full.castShadow=full.receiveShadow=true;scene.add(full)
 const dummy=new T.Object3D()
 for(const part of parts.filter(a=>a[4])){
  const instances=part[4],leaf=part[1]>12,pine=part[1]===13
  const material=leaf?new T.MeshLambertMaterial({map:pine?tex.pine:tex.oak,color:pine?0x9dbcae:0xe4edcd,alphaTest:.41,side:T.DoubleSide,shadowSide:T.DoubleSide}):flatMat
  const o=new T.InstancedMesh(unpack([part],true),material,instances.length)
  instances.forEach(([x,y,z,k,t],j)=>{
   dummy.position.set(x,y,z);dummy.rotation.y=t;dummy.scale.setScalar(k);dummy.updateMatrix();o.setMatrixAt(j,dummy.matrix)
  })
  o.castShadow=o.receiveShadow=true;trees.push(o);scene.add(o)
  if(!leaf)continue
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
 renderer.setPixelRatio(Math.min(1.45,Math.max(1.1,devicePixelRatio)))
 installSky()
 renderer.shadowMap.enabled=true;renderer.shadowMap.autoUpdate=false;renderer.shadowMap.needsUpdate=true;renderer.shadowMap.type=T.PCFShadowMap
 light=new T.DirectionalLight(0xffefd9,2.61)
 light.position.set(673,238,1468);light.target.position.set(835,0,1288)
 light.castShadow=true;light.shadow.mapSize.set(2048,2048)
 Object.assign(light.shadow.camera,{left:-212,right:212,top:204,bottom:-204,near:1,far:740});light.shadow.camera.updateProjectionMatrix()
 light.shadow.normalBias=.21;light.shadow.bias=-.00046;light.shadow.radius=1.18
 scene.add(light,light.target,new T.HemisphereLight(0xe0edff,0xe0cebd,1.49))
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




function installSky(){
 backdrop=new T.Mesh(new T.SphereGeometry(8200,40,22),new T.ShaderMaterial({
  side:T.BackSide,depthWrite:false,
  vertexShader:`varying vec3 direction;
  void main(){direction=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}`,
  fragmentShader:`varying vec3 direction;
  float rnd(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
  float noise2(vec2 p){
   vec2 i=floor(p);vec2 f=fract(p);f=f*f*(3.-2.*f);
   return mix(mix(rnd(i),rnd(i+vec2(1,0)),f.x),mix(rnd(i+vec2(0,1)),rnd(i+1.),f.x),f.y);
  }
  void main(){
   vec3 dir=normalize(direction);
   float h=max(0.,dir.y);
   vec3 c=mix(vec3(.74,.83,.89),vec3(.041,.21,.52),pow(smoothstep(0.,.7,h),.36));
   vec2 p=dir.xz/(h+.037)*vec2(1.58,2.3)+8.7;
   float f=noise2(p)*.5+noise2(p*2.38)*.25+noise2(p*5.1)*.14+noise2(p*11.3)*.07+noise2(p*26.2)*.04;
   c=mix(c,vec3(.97,.964,.953),smoothstep(.602,.85,f)*smoothstep(0.,.23,h)*.64);
   c+=vec3(1.,.74,.49)*.43*pow(max(0.,dot(dir,normalize(vec3(-.68,1.,.75)))),12.);
   gl_FragColor=vec4(c,1.);
   #include <colorspace_fragment>
  }`
 }))
 backdrop.frustumCulled=false;backdrop.renderOrder=9999;scene.add(backdrop)
 mirror=new T.WebGLRenderTarget(768,512,{depthBuffer:true})
}
const reflectCam=new T.PerspectiveCamera(),clip=new T.Plane(new T.Vector3(0,0,1),-1266.9)
function prepareView(dist,high){
 const lake=controls.target.x>630&&(controls.target.z<1154||camera.position.z<1140&&controls.target.z<1250)
 const local=controls.target.x<325?'west':controls.target.z>1480||camera.position.z>1680&&dist<500?'south':lake?'lake':'east'
 const key=local+(high?'hi':'lo')
 if(!drag&&shadowKey!==key){
  const [x,z,span]=local==='west'?[63,1131,186]:local==='lake'?[925,1010,251]:local==='south'?[834,1561,170]:[835,1286,175]
  light.position.set(x-162,238,z+180);light.target.position.set(x,0,z)
  Object.assign(light.shadow.camera,{left:-span,right:span,top:span,bottom:-span})
  light.shadow.camera.updateProjectionMatrix()
  renderer.shadowMap.needsUpdate=true;shadowKey=key
 }
 env.spec.value=0;env.mirrorTex.value=null
 if(!high||drag||dist>430||(!lake&&(dist>210||camera.position.z<1267||Math.abs(camera.position.x-835)>115)))return
 camera.updateMatrixWorld()
 const c=reflectCam
 c.copy(camera);if(lake)c.position.y=.76-camera.position.y;else c.position.z=2530.6-camera.position.z
 const dir=camera.getWorldDirection(new T.Vector3());if(lake)dir.y*=-1;else dir.z*=-1
 c.up.copy(camera.up);c.lookAt(c.position.clone().add(dir));c.updateMatrixWorld()
 env.capture.value.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse)
 const material=full.material
 full.material=flatMat;westWall.material=flatMat
 const needs=renderer.shadowMap.needsUpdate
 renderer.shadowMap.needsUpdate=false
 renderer.clippingPlanes=[lake?new T.Plane(new T.Vector3(0,1,0),-.625):clip]
 renderer.setRenderTarget(mirror)
 renderer.render(scene,c)
 renderer.setRenderTarget(null);renderer.clippingPlanes=[]
 renderer.shadowMap.needsUpdate=needs
 full.material=material;westWall.material=material
 env.mirrorTex.value=mirror.texture;env.spec.value=lake?2:1
}



