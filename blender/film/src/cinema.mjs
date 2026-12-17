let mixFrame,acc,passCam,accum,postCam,target,post,quad,uniforms,folium,skyUV
const fade=(a,b,t)=>{const f=Math.min(1,Math.max(0,(t-a)/(b-a)));return f*f*(3-2*f)}
const vec=(...a)=>new T.Vector3(...a)
const lightSet=[
 [-.82,.41,.62,0xffd69b,3.32,1.26,0xffead5,.00154],
 [-.73,.74,.62,0xffebc9,2.97,1.46,0xdbe8ed,.00186],
 [-.83,.85,.55,0xffe5bc,3.06,1.49,0xdbe8ed,.00202],
 [-.72,.49,.74,0xffcc85,3.26,1.38,0xffdfbf,.00235],
 [-.91,.31,.55,0xffb96c,3.76,1.28,0xffcb9a,.0025],
 [-.85,.186,.55,0xffb471,3.8,1.09,0xffbc88,.00295]
]
function installSky(){
 skyUV={mist:{value:new T.Color()},dome:{value:null},sun:{value:vec()},time:{value:0},dusk:{value:0}}
 backdrop=new T.Mesh(new T.SphereGeometry(4700,44,28),new T.ShaderMaterial({
  side:T.BackSide,depthWrite:false,uniforms:skyUV,
  vertexShader:`varying vec3 direction;
   void main(){direction=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}`,
  fragmentShader:`varying vec3 direction;uniform vec3 sun;uniform sampler2D dome;uniform float time,dusk;uniform vec3 mist;
   void main(){
    vec3 r=normalize(direction);
    float alt=max(r.y,0.);
    vec2 uv=vec2(fract(atan(r.z,r.x)*.159155+.18+time*.00052),.50+asin(clamp(alt,0.,.9999))*.31831);
    vec3 raw=texture2D(dome,uv).rgb;
    vec3 film=raw/(.45+raw);
    float clouds=smoothstep(.34,.88,film.r*.87+film.g*.13);
    vec3 c=mix(vec3(.85,.91,.94),vec3(.055,.265,.584),pow(smoothstep(0.,.67,alt),.48));
    c=mix(c,film*.78+.25,clouds*.84);
    vec3 sunset=mix(vec3(1.5,.56,.23),vec3(.13,.18,.39),smoothstep(.0,.45,alt));
    sunset=mix(sunset,mix(vec3(1.47,.77,.37),vec3(.47,.32,.36),alt),.61*clouds);
    float proximity=length(r-sun);
    c=mix(c,sunset,dusk)+vec3(1.,.58,.19)*(.15+dusk*.69)*exp(-proximity*4.6);
    c+=vec3(1.4,.83,.43)*(.073/(proximity+.01)+3.*(1.-smoothstep(.016,.017,proximity)));
    if(dusk>.4)c=mix(mist,c,smoothstep(-.035,.092,r.y));
    gl_FragColor=vec4(c,1.);
   }`
 }))
 backdrop.renderOrder=10000;backdrop.frustumCulled=false;scene.add(backdrop)
 mirror=new T.WebGLRenderTarget(1152,528,{type:T.HalfFloatType})
}
function leaf(){
 const geo=new T.BufferGeometry(),p=[],uv=[],indices=[]
 for(let j=0;j<=30;j++)for(let k=0;k<=120;k++){
  let a=(k-60)/60,r=j/30
  const th=a*1.168
  let reach=r*(1-.27*Math.exp(-Math.abs(a)*27)-.105*a*a+.012*Math.cos(29*a)+.009*Math.cos(51*a)+.005*Math.cos(96*a))
  p.push(reach*Math.sin(th),reach*Math.cos(th)-.45,.19*reach*reach*Math.cos(3*th)+.024*reach*Math.sin(th*19))
  uv.push(k/120,r)
  let i=j*121+k
  if(j&&k)indices.push(i-122,i-121,i,i-122,i,i-1)
 }
 geo.setAttribute('position',new T.Float32BufferAttribute(p,3));geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(indices)
 const g=new T.Group()
 const m=new T.ShaderMaterial({side:T.DoubleSide,vertexShader:`varying vec2 q;void main(){q=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 q;
 void main(){
  float a=q.x*2.-1.;
  float v=a*42.+sin(q.y*2.8+a*8.)*.085;
  float veins=pow(abs(cos(v*3.141592)),26.);
  float detail=pow(abs(cos(v*12.566)),8.);
  float rnd=fract(sin(dot(floor(q*420.),vec2(54.4,12.72)))*5728.);
  vec3 c=mix(vec3(.21,.054,.003),vec3(.93,.466,.009),smoothstep(.03,.96,q.y));
  c+=vec3(.28,.18,.04)*(veins*.93+.27*detail+.14*rnd+.39*cos(v*.58));
  c+=vec3(1.,.59,.18)*smoothstep(.974,1.,q.y)*.42;
  gl_FragColor=vec4(c,1.);
 }`})
 g.add(new T.Mesh(geo,m))
 const stem=new T.CatmullRomCurve3([vec(0,-.449,.0),vec(.01,-.66,.027),vec(.1,-.92,.036),vec(.24,-1.03,.068)])
 g.add(new T.Mesh(new T.TubeGeometry(stem,20,.013,7,false),new T.MeshBasicMaterial({color:0xb98e42})))
 scene.add(g);return g
}
async function configure(){
 const raw=atob($('hdr').textContent),buf=new Uint8Array(raw.length)
 for(let i=0;i<raw.length;i++)buf[i]=raw.charCodeAt(i)
 const {data,width,height}=new HDRLoader().parse(buf.buffer)
 const skyTex=new T.DataTexture(data,width,height,T.RGBAFormat,T.HalfFloatType)
 skyTex.flipY=true;skyTex.magFilter=skyTex.minFilter=T.LinearFilter;skyTex.wrapS=T.RepeatWrapping;skyTex.needsUpdate=true
 skyUV.dome.value=skyTex
 renderer.setSize(W,H,false)
 camera.aspect=W/H;camera.near=.13;camera.far=6000
 controls={target:vec()};selected=-1
 const gl=renderer.getContext()
 console.log('GPU',gl.getParameter(gl.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL))
 target=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,samples:4,depthTexture:new T.DepthTexture(W,H,T.UnsignedIntType)})
 uniforms={frame:{value:target.texture},depth:{value:target.depthTexture},unit:{value:new T.Vector2(1/W,1/H)},focus:{value:30},blur:{value:0},warm:{value:0},time:{value:0},fade:{value:1},flare:{value:new T.Vector2(-2,-2)},exposure:{value:1}}
 const fx=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms,
 vertexShader:`varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`uniform sampler2D frame,depth;uniform float focus,blur,warm,time,fade,exposure;uniform vec2 unit,flare;varying vec2 vUv;
 float noise(vec2 uv){return fract(52.982*fract(.06711*uv.x+.005837*uv.y));}
 float zAt(vec2 uv){return .13/(1.-texture2D(depth,uv).r*(1.-.13/6000.));}
 void main(){
  vec2 uv=vUv;
  float z=zAt(uv);
  float n=noise(gl_FragCoord.xy+fract(time*7.9)*17.);
  vec3 c=texture2D(frame,uv).rgb;
  float radius=min(23.,abs(1.-focus/max(z,.1))*blur)*(.0005208/unit.x);
  vec2 rot=vec2(cos(n*6.28),sin(n*6.28));
  mat2 spin=mat2(-.73737,.67549,-.67549,-.73737);
  if(radius>.48){
   float w=1.;
   for(int i=1;i<=28;i++){
    rot=spin*rot;
    vec2 p=uv+unit*radius*rot*sqrt(float(i)*.035715);
    float wt=1.-.68*smoothstep(0.,.34,(z-zAt(p))/z);
    c+=texture2D(frame,p).rgb*wt;w+=wt;
   }
   c/=w;
  }
  float occ=0.;
  if(z<295. && z>2. && radius<3.5){
    vec2 dir=vec2(.886,.464);
    float base=max(1.,.013*z);
    for(int k=0;k<6;k++){
     dir=spin*dir;
     vec2 d=dir*unit*clamp(.16/unit.y/z,2.,16.)*(1.+float(k)*.26);
     float a=(z-zAt(uv+d))/base,b=(z-zAt(uv-d))/base;
     occ+=clamp(1.2*(a+b)-.017,0.,1.)*exp(-max(abs(a),abs(b))*1.25);
    }
    c*=1.-.63*occ*(1.-smoothstep(1.5,3.5,radius))/6.;
  }
  vec3 glow=vec3(0.);
  for(int i=0;i<12;i++){
   rot=spin*rot;
   glow+=max(texture2D(frame,uv+unit*rot*(float(i)*2.1+1.)).rgb-.69,vec3(0.));
  }
  c+=glow*(.014+warm*.007);
  vec2 p=uv-.5;float s=length((uv-flare)*vec2(2.2,1.));
  c+=vec3(.35,.153,.041)*exp(-s*3.15);
  c+=vec3(.08,.04,.016)*exp(-abs(uv.y-flare.y)*120.)*exp(-s*3.);
  c*=exposure*(1.03-.62*dot(p,p));
  c=(c*(2.05*c+.035))/(c*(2.*c+.76)+.18);
  float y=dot(c,vec3(.25,.66,.09));
  c=mix(vec3(y),c,1.06);
  c+=vec3(-.007,.012,.019)*pow(1.-y,2.)+vec3(.056,.011,-.028)*y*warm;
  c=pow(clamp(c,0.,1.),vec3(.48));
  c=(c-.5)*1.072+.492;
  c+=.012*(n-.5);
  gl_FragColor=vec4(clamp(c,0.,1.)*fade,1.);
 }`})
 post=new T.Scene();quad=new T.OrthographicCamera(-1,1,1,-1,0,1)
 post.add(new T.Mesh(new T.PlaneGeometry(2,2),fx))
 mixFrame=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:false})
 acc=new T.WebGLRenderTarget(W,H,{type:T.HalfFloatType,depthBuffer:false})
 accum=new T.Scene();postCam=new T.Scene()
 const plane=new T.PlaneGeometry(2,2)
 const add=new T.ShaderMaterial({depthTest:false,depthWrite:false,transparent:true,blending:T.AdditiveBlending,
  uniforms:{c:{value:mixFrame.texture}},vertexShader:fx.vertexShader,fragmentShader:'uniform sampler2D c; varying vec2 vUv; void main(){gl_FragColor=vec4(texture2D(c,vUv).rgb/3.,1.);}'})
 accum.add(new T.Mesh(plane,add))
 postCam.add(new T.Mesh(plane,new T.ShaderMaterial({depthWrite:false,depthTest:false,vertexShader:fx.vertexShader,uniforms:{c:{value:acc.texture}},fragmentShader:'uniform sampler2D c; varying vec2 vUv; void main(){gl_FragColor=texture2D(c,vUv);}' })))
 folium=leaf()
 window.make=compose
 window.ready=true
}
function compose(i,f){
 if(W>1200){
  renderer.setRenderTarget(acc);renderer.clear()
  for(const off of [-.174,0,.174]){
   renderSub(i,Math.max(0,Math.min(f+off,shots[i][1]-1)),off)
   renderer.setRenderTarget(acc);renderer.autoClear=false;renderer.render(accum,quad);renderer.autoClear=true
  }
  renderer.setRenderTarget(null);renderer.render(postCam,quad)
 }else renderSub(i,f,0)
 return canvas.toDataURL('image/jpeg',.975)
}
function renderSub(i,f,off){
 const {cam,roll,season,time,u}=setup(i,f)
 const [x,y,z,tx,ty,tz,fov]=cam
 const [lx,ly,lz,lc,power,fill,haze,density]=lightSet[season]
 if(i!==selected){
  selected=i
  const s=setup(i,shots[i][1]*.5).cam
  const span=[89,218,90,174,54,74,157,152,170,139,158,165,239][i]
  light.target.position.set(s[3],0,s[5])
  light.position.copy(light.target.position).addScaledVector(vec(lx,ly,lz),305)
  light.color.setHex(lc);light.intensity=power
  light.shadow.normalBias=.00076*span;light.shadow.bias=-.000135
  Object.assign(light.shadow.camera,{left:-span,right:span,top:span,bottom:-span,far:1040});light.shadow.camera.updateProjectionMatrix()
  renderer.shadowMap.needsUpdate=true
  scene.children.find(o=>o.isHemisphereLight).intensity=fill
  scene.fog.color.setHex(haze);scene.fog.density=density
  skyUV.mist.value.setHex(haze);skyUV.sun.value.set(lx,ly,lz).normalize()
  skyUV.dusk.value=[.23,.05,.035,.25,.5,.94][season]
  uniforms.warm.value=skyUV.dusk.value+.1
 }
 camera.position.set(x,y,z);controls.target.set(tx,ty,tz)
 camera.fov=fov;camera.lookAt(controls.target);camera.rotateZ(roll*Math.PI/180)
 camera.updateProjectionMatrix()
 if(W>1200){camera.projectionMatrix.elements[8]+=off*2.5/W;camera.projectionMatrix.elements[9]+=(off===0?.42:-.21)/H}
 camera.updateMatrixWorld(true)
 const screen=skyUV.sun.value.clone().multiplyScalar(4800).add(camera.position).project(camera)
 uniforms.flare.value.set(screen.z>1?-3:screen.x*.5+.5,screen.y*.5+.5)
 env.clock.value=skyUV.time.value=uniforms.time.value=time
 let focal=camera.position.distanceTo(controls.target)
 uniforms.focus.value=focal;uniforms.blur.value=.48
 uniforms.exposure.value=[.94,.93,.96,1.04,1.07,1.17][season]
 uniforms.fade.value=fade(0,.64,time)*(1-fade(54,54.99,time))
 folium.visible=false
 if(i===0||i===2||i===12){
  let w=i===0?u:i===2?u*1.38-.1:(u-.12)*1.63
  const v=i===0?.54+w*w*1.23:i===2?1.47:1.13-w*.45
  const ss=i===0?.098:i===2?.078:.092
  const a=i===0?-.39+w*2.31:i===2?-.99+w*2.07:1.21-w*2.14
  const b=i===0?.275-.63*w+.21*Math.sin(w*9):i===2?.45-1.01*w+.18*Math.sin(7*w):.95-1.76*w+.16*Math.sin(8*w)
  const extent=v*Math.tan(fov*Math.PI/360)
  folium.position.copy(vec(a*extent*camera.aspect,b*extent,-v).applyMatrix4(camera.matrixWorld))
  folium.scale.setScalar(ss);folium.quaternion.copy(camera.quaternion)
  folium.rotateZ(-.69+w*3.7);folium.rotateY(.65*Math.sin(13*w));folium.rotateX(.57*Math.cos(11*w))
  folium.visible=w>=-.15&&w<1.64
  if(i===0||i===12){
   const k=i===0?fade(.16,.48,w):1.-fade(.25,.74,w)
   uniforms.focus.value=1/((1.-k)/v+k/focal);uniforms.blur.value=13*(1-k)+.18*k
  }else uniforms.blur.value=.105
 }
 if(i===2)uniforms.focus.value=8
 if(i===3||i===11)uniforms.blur.value=.23
 if(i===4)uniforms.blur.value=1.4
 prepareView(focal,true)
 renderer.setRenderTarget(target);renderer.render(scene,camera)
 renderer.setRenderTarget(W>1200?mixFrame:null);renderer.render(post,quad)
}
init().catch(e=>{console.error(e.stack);window.fail=true})



