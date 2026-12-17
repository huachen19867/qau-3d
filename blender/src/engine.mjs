function draw(){
 if(queued||failed||viewingStill)return
 queued=requestAnimationFrame(()=>{
  queued=0
  const dist=camera.position.distanceTo(controls.target)
  camera.near=Math.max(.10,dist*.015);camera.updateProjectionMatrix()
  const fast=drag&&dist>45
  const high=$('detail').checked
  westWall.visible=$('walls').checked
  for(const p of proxies)p.visible=drag||dist>=1180||!high
  full.visible=!fast;quick.visible=fast
  for(const o of trees)o.visible=!drag&&dist<1180&&high
  if(drag&&westWall.visible&&controls.target.x>450)westWall.visible=false
  scene.fog.density=Math.min(.00085,.32/dist)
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
   if(typ>6.5&&typ<7.5)diffuseColor.rgb*=(.59+texture2D(weather,uvp*.155).g)*(.77+.47*valueN(uvp*.13));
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
 const str=atob($('mesh').textContent),packed=new Uint8Array(str.length)
 for(let i=0;i<str.length;i++)packed[i]=str.charCodeAt(i)
 $('mesh').textContent=''
 const buf=await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 const ar=new Int16Array(buf),col=new Uint8Array(buf),parts=JSON.parse($('parts').textContent)
 const lut=Array.from({length:256},(_,i)=>Math.round(255*Math.pow(i/255,2.2)))
 scene=new T.Scene();scene.fog=new T.FogExp2(0xd9e3e8,.00072)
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
  const leaf=part[1]>12,pine=part[1]===13
  const material=leaf?new T.MeshLambertMaterial({map:pine?tex.pine:tex.oak,color:pine?0x9dbcae:0xe4edcd,alphaTest:.41,side:T.DoubleSide,shadowSide:T.DoubleSide}):flatMat
  const geo=unpack([part],true),cells=new Map()
  for(const spec of part[4]){
    const key=Math.floor(spec[0]/250)+','+Math.floor(spec[2]/250)
    if(!cells.has(key))cells.set(key,[])
    cells.get(key).push(spec)
  }
  for(const instances of cells.values()){
  const o=new T.InstancedMesh(geo,material,instances.length)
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
 }
 if(cursor*22!==buf.byteLength)throw Error('mesh size mismatch')
 renderer=new T.WebGLRenderer({canvas,antialias:true,alpha:true,powerPreference:'high-performance'})
 renderer.setPixelRatio(Math.min(1.45,Math.max(1,devicePixelRatio)))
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
 window.addEventListener('resize',()=>{resize();reset()});resize();reset()
 $('loading').hidden=true
 canvas.dataset.tris=cursor
}
init().catch(fallback)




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
 const {x:cx,z:cz}=controls.target
 const lake=cx>630&&cx<1140&&cz>958&&(cz<1154||camera.position.z<1140&&cz<1250)||selected===25&&camera.position.z>1428
 const span=dist>470?340:dist>232?224:dist>110?149:98
 const x=Math.round(cx/70)*70,z=Math.round(cz/70)*70
 const local=x+','+z+','+span
 const key=local+(high?'hi':'lo')
 if(!drag&&shadowKey!==key){
  light.shadow.normalBias=span*.00098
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







