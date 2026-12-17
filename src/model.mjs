import * as T from 'three'
import data from './survey.json' with { type:'json' }
import glyphs from './glyphs.json' with { type:'json' }

export function createCampus(){
const scene=new T.Group(), P=data.p, pi=Math.PI,tau=pi*2,{cos,sin,hypot}=Math
scene.name='青岛农业大学 · 城阳'
scene.userData.source=data.attribution
let seed=1951
const rnd=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)
const pick=a=>a[Math.floor(rnd()*a.length)]
const chalk=0xfaf4e5,shell=0xe6dfce,white=0xfffdf3,slate=0x738080,glass=0x426272,brick=0xb3563d,trim=0xe7cfad,stone=0xc6b9a6,walk=0xe9d7b5,ash=0x8f9996,grass=0x9bb879,water=0x43a2a4,deep=0x388e9c
const mat=new T.MeshStandardMaterial({roughness:.88,vertexColors:true})
const rgb=new Map()
function col(c){
 if(typeof c!=='number')return c
 if(!rgb.has(c))rgb.set(c,new T.Color(c).toArray())
 return rgb.get(c)
}
const tint=(c,k)=>col(c).map(v=>v*k)
let V=[],C=[],I=[],name='地台',terrain=true
const shade=[],avoid=[],streets=[],rows=[]
function flush(next,proto=false){
 let geo
 if(V.length){
  geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(V,3))
  geo.setAttribute('color',new T.Uint8BufferAttribute(C,3,true))
  geo.setIndex(I)
  geo.computeVertexNormals()
  if(!proto){
   const m=new T.Mesh(geo,mat)
   m.castShadow=!terrain;m.receiveShadow=true;m.name=name;m.userData.ground=terrain;scene.add(m)
  }
 }
 name=next;V=[];C=[];I=[]
 return geo
}
function face(a,b,c,d,color,lo=1){
 const i=V.length/3,[r,g,h]=col(color)
 V.push(...a,...b,...c);if(d)V.push(...d)
 const k=Math.min(255,Math.round(r*255)),l=Math.min(255,Math.round(g*255)),m=Math.min(255,Math.round(h*255))
 C.push(k*lo,l*lo,m*lo,k*lo,l*lo,m*lo,k,l,m)
 I.push(i,i+1,i+2)
 if(d){C.push(k,l,m);I.push(i,i+2,i+3)}
}
const point=(p,h)=>[p[0],h,p[1]]
const area=p=>p.reduce((a,[x,z],i)=>a+x*p[(i+1)%p.length][1]-z*p[(i+1)%p.length][0],0)
function edges(p,fn,closed=true){
 for(let i=1;i<p.length+(closed?1:0);i++){
  let a=p[i-1],b=p[i%p.length],x=b[0]-a[0],z=b[1]-a[1],d=hypot(x,z)
  if(d>.03)fn(a,b,d,Math.atan2(z,x),i)
 }
}
function rect(x,z,w,d,a=0){
 let u=cos(a)*w/2,v=sin(a)*w/2,s=-sin(a)*d/2,t=cos(a)*d/2
 return [[x-u-s,z-v-t],[x+u-s,z+v-t],[x+u+s,z+v+t],[x-u+s,z-v+t]]
}
const oval=(x,z,r,d=r,n=48)=>Array.from({length:n},(_,i)=>[x+cos(tau*i/n)*r,z+sin(tau*i/n)*d])
const clean=p=>p.filter(([x,z],i)=>hypot(x-p[(i+1)%p.length][0],z-p[(i+1)%p.length][1])>.03)
function base(poly,y,h,c,roof=c,bottom=false){
 let p=area(poly)<0?[...poly].reverse():poly
 if(h)edges(p,(a,b)=>face(point(b,y),point(a,y),point(a,y+h),point(b,y+h),c,h>3?.65:.9))
 if(roof!==null){
  if(p.length===4)face(...[p[3],p[2],p[1],p[0]].map(a=>point(a,y+h)),roof)
  else for(let [a,b,k] of T.ShapeUtils.triangulateShape(p.map(v=>new T.Vector2(...v)),[])){
   face(point(p[k],y+h),point(p[b],y+h),point(p[a],y+h),null,roof)
   if(bottom)face(point(p[a],y),point(p[b],y),point(p[k],y),null,c)
  }
 }
}
function box(x,z,w,d,y,h,c,a=0,roof=c){base(rect(x,z,w,d,a),y,h,c,roof)}
function disc(x,z,r,y,h,c,n=36,rt=r){
 if(rt===r)return base(oval(x,z,r,r,n),y,h,c)
 const p=oval(x,z,r,r,n),q=oval(x,z,rt,rt,n)
 for(let i=0;i<n;i++){let j=(i+1)%n;face(point(p[j],y),point(p[i],y),point(q[i],y+h),point(q[j],y+h),c,.78)}
 if(rt)base(q,y+h,0,c)
}
function link(a,b,w,y,h,c,extra=0){
 const dx=b[0]-a[0],dz=b[1]-a[1]
 box((a[0]+b[0])/2,(a[1]+b[1])/2,hypot(dx,dz)+extra,w,y,h,c,Math.atan2(dz,dx))
}
function line(p,w,y,c,closed=false,h=0){
 edges(p,(a,b)=>link(a,b,w,y,h,c),closed)
}
function path(p,w,y,c){
 line(p,w,y,c)
 for(let i=1;i<p.length-1;i++)disc(...p[i],w/2,y,0,c,12)
}
function mix(a,b,t){return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]}
function inside(x,z,p){
 let k=false
 for(let i=0,j=p.length-1;i<p.length;j=i++){
  const [a,b]=p[i],[c,d]=p[j]
  if((b>z)!=(d>z)&&x<(c-a)*(z-b)/(d-b)+a)k=!k
 }
 return k
}
function protect(p,ao=0){
 let x=p.map(a=>a[0]),z=p.map(a=>a[1])
 avoid.push([Math.min(...x)-2,Math.min(...z)-2,Math.max(...x)+2,Math.max(...z)+2,p])
 if(ao)shade.push([p,ao])
}
function road(p,w=7,tree=false,main=false){
 let y=main?.34:w>5?.24:.14
 path(p,w+1.8,y-.045,w>5?0xd4cfbd:0xb7b996);path(p,w,y,w>5?(main?0x7d8788:0x9ca4a0):walk)
 edges(p,(a,b,d,t)=>{
  streets.push([a,b,w*.5])
  if(w>=9)for(let j=1;j<d-3;j+=7)link(mix(a,b,j/d),mix(a,b,(j+3)/d),.2,y+.035,0,0xfff6dc)
  if(tree&&d>8)for(let side of [-1,1])rows.push([a,b,side*(w/2+3),9])
 },false)
}
const east=P['533607786'].slice(0,-1),west=P['607952192'].slice(0,-1)
const rim=[[-64,965],[230,965],[332,1016],[1188,313],[1417,580],[1400,1475],[875,1490],[873,1718],[789,1718],[789,1491],[323,1501],[323,1077],[154,1239],[-64,1471],[-152,1393],[-67,1283]]
base(rim,-19,14,0xd5cec0,0xfaf7e9,true)
base(rim,-5,1.45,0xa78b5d)
base(rim,-3.55,3.33,0xfff8e9,0xe3dfd0)
base(east,-.22,.22,grass);base(west,-.22,.22,grass)
for(const border of [east,west]){
 edges(border,(a,b,d)=>{
  const n=Math.ceil(d/6)
  for(let k=0;k<n;k++){
   const [x,z]=mix(a,b,(k+.5)/n)
   if((x>790&&x<879&&z>1686)||(x>1350&&Math.abs(z-1220)<18)||(Math.abs(x-374)<10&&(Math.abs(z-1226)<12||z<1060))||(x>299&&x<323&&Math.abs(z-1033)<13))continue
   link(mix(a,b,k/n),mix(a,b,(k+1)/n),1.3,0,1,0xc3ba9d)
  }
 })
}
road([[-82,1443],[135,1220],[349,1034],[1188,346]],28,true,true)
road([[1188,346],[1390,590],[1376,1466]],28,true,true)
road([[349,1034],[347,1477]],26,true,true)
for(let p of [[[349,1034],[1188,346]],[[1388,600],[1376,1466]],[[349,1062],[347,1477]]])line(p,3,.4,0x879e65)
for(let [p,kind,id] of data.roads){
 let w=kind==='residential'?11:kind==='service'?6:kind==='pedestrian'?4:2.75
 if(['533630060','533630062','546402490','546402492','778030763','778030768','778030765','546402494','533630064','778030752'].includes(id))w=7.6
 road(p,w,w>6)
}
for(let p of [
 [[394,1231],[393,1054],[471,990],[546,919],[683,811],[1004,554],[1186,401],[1349,602],[1338,1100]],
 [[393,1230],[392,1433],[534,1431],[593,1406]],[[520,1233],[519,1430]],[[392,1340],[543,1339]],
 [[547,1107],[551,931]],[[541,1110],[421,1109],[393,1086]],[[612,1092],[616,864]],[[689,999],[685,809]],
 [[998,862],[997,592],[990,564]],[[903,909],[900,664]],[[1079,858],[1093,835],[1113,702],[1095,591],[1083,522]],
 [[1178,900],[1186,846],[1225,752],[1203,600],[1230,532],[1150,471]],
 [[1185,849],[1342,850]],[[1210,780],[1342,779]],[[1216,696],[1342,696]],[[1223,601],[1342,601]],
 [[1000,697],[1213,697]],[[1000,587],[1110,587]],[[1001,751],[1216,751]],[[1000,807],[1200,807]],
 [[1000,641],[1100,641]],[[1110,570],[1208,570]],[[1103,622],[1206,622]],
 [[-49,1190],[127,1188],[230,1100],[316,1033]],[[40,984],[39,1150],[65,1187],[3,1268],[-85,1373]],
 [[43,1054],[209,1056],[310,1032]],[[122,989],[121,1136],[132,1186]],[[42,1113],[122,1110]],[[26,1190],[-3,1224],[-51,1294]]
])road(p,7.6,true)
road([[363,1048],[374,1056],[393,1054]],8)
road([[353,1227],[392,1232]],10)
for(let z of [1020,1096,1163,1218,1265])road([[-48,z],[-39,z]],4)
road([[813,1472],[812,1699]],10,true);road([[854,1473],[852,1699]],10,true)
box(834,1476,42,10,0,.38,walk)
box(833,1509,29,5,0,.27,0x65943c)
road([[835,1475],[834,1503]],3)
road([[833,1560],[832,1699]],3)
for(let z of [1220,1227])for(let side of [-1,1]){
 const x=z===1220?1356:374
 box(x,z+side*12,6,3,0,3.1,brick)
 box(x,z+side*12,7,3.3,3.1,.4,chalk)
}
for(let x of [809,855]){
 box(x,1697,4,9,0,3.8,stone)
 box(x,1697,5,10,3.8,.45,chalk)
}
for(let j=0;j<9;j++)box(817+j*4,1681,2,6,.33,0,white)
flush('虹子湖 · 虹子河')
const lake=clean(P['546402499'])
function pond(p){
 base(p,.38,0,water)
 line(p,2.2,.39,0x81c8b8,true);line(p,1,.42,0xd8cfad,true,.61)
 protect(p)
}
pond(lake)
for(let [p,w] of [[P['778030788'].concat([[644,1440],[645,1457]]),11],[P['778030769'],8],[[[374,1463],[644,1457],[834,1454],[1119,1447],[1353,1444]],17]]){
 path(p,w+2,.28,stone);path(p,w,.385,deep)
 edges(p,(a,b)=>streets.push([a,b,w/2]),false)
}
for(let k=0;k<700;k++){
 let x=938+rnd()*143,z=1030+rnd()*120
 if(inside(x,z,lake))box(x,z,1+rnd()*4,.09+rnd()*.17,.426,0,pick([0x7ec5bc,0x53b0b3,0x9bdbce]))
}
for(let [x,z,w,d] of [[642,1235,20,8],[642,1406,22,8],[1119,1404,19,9],[795,1151,6,17],[877,1150,6,17],[676,1127,6,22],[1111,1239,22,7]]){
 box(x,z,w,d,.46,.75,shell)
 for(let s of [-1,1])box(x+(d>w?s*w/2:0),z+(d>w?0:s*d/2),d>w?.4:w,d>w?d:.4,1.2,.8,white)
}
flush('广场铺装')
function plaza(x,z,w,d,c=0xdacbb7,grid=0){
 let p=rect(x,z,w,d);base(p,.33,0,c);protect(p)
 if(grid){
  for(let i=0;i<w;i+=grid)box(x-w/2+i,z,.13,d,.352,0,stone)
  for(let i=0;i<d;i+=grid)box(x,z-d/2+i,w,.13,.352,0,stone)
  line(rect(x,z,w-6,d-6),1,.365,0xb29c87,true)
 }
}
plaza(834,1370,117,143,0xe2d5c3,5.85)
plaza(834,1282,116,38,shell,4)
plaza(835,1191,111,59,0xd8c1ac,5)
plaza(650,1000,56,29)
plaza(1146,672,53,48)
plaza(537,1170,20,80)
for(let x of [752,951,1039])road([[x,1330],[x,1402]],3)
for(let [x,z,r] of [[1014,1006,27],[83,1150,22],[1116,688,12],[176,1085,12]]){
 disc(x,z,r,.35,.12,walk,64);protect(oval(x,z,r))
 for(let i=0;i<3;i++)line(oval(x,z,r*(.86-i*.25)),.84,.49,i===1?white:0xb98e73,true)
 disc(x,z,r*.19,.48,.43,stone);disc(x,z,r*.16,.91,.1,water)
}
flush('图书馆')
terrain=false
const panes=[0x426273,0x557683,0x668491,0x354e5b,0x77919a,0x436270,0x375364]
const roofs=[0xc3c5ba,0xcac8ba,0xb6bdb6,0xb0b8b2]
function building(src,floors,style=0,tag='',level=3.82){
 if(tag)flush(tag)
 let p=clean(src)
 if(area(p)<0)p.reverse()
 const h=floors*level+.6, dorm=style===1, tintBrick=style===3?0xbb8061:style===1?0xca8058:brick
 protect(p,.48)
 base(p,0,h,style===2?0xeee3ce:chalk,pick(roofs))
 edges(p,(a,b,len,t,e)=>{
  const dx=cos(t),dz=sin(t)
  function slab(u,v,w,d,y,H,c){
   box(a[0]+dx*u+dz*v,a[1]+dz*u-dx*v,w,d,y,H,c,t)
  }
  function panel(i,j,off,y,ht,c,factor=1){
   const A=[a[0]+dx*i+dz*off,a[1]+dz*i-dx*off],B=[a[0]+dx*j+dz*off,a[1]+dz*j-dx*off]
   face(point(B,y),point(A,y),point(A,y+ht),point(B,y+ht),c,factor)
  }
  slab(len/2,0,len+.24,.44,h,.65,shell)
  slab(len/2,0,len+.38,.58,h+.64,.12,white)
  slab(len/2,.12,len+.42,.52,h-.53,.45,white)
  if(len<4)return
  panel(0,len,.05,0,1.15,0x9c9990)
  let bays=Math.max(1,Math.round((len-1)/(dorm?3.65:4.24))),step=(len-1)/bays
  let warm=style!==2&&(len>12||style===3)
  for(let k=0;k<floors;k++){
   let y=k*level+.6,hh=level*(dorm?.54:.61)
   if(warm)panel(.6,len-.6,.075,y+.15,level-.41,tintBrick,.81)
   if(!dorm||k%2===0)slab(len/2,.18,len,.42,y-.15,.28,white)
   for(let i=0;i<bays;i++){
    const u=.5+(i+.5)*step,w=step*(dorm?.64:.79),l=u-w/2,r=u+w/2,bt=y+.87
    const glaze=pick(panes)
    panel(l-.13,r+.13,.11,bt-.12,hh+.22,0xf3e8d4)
    panel(l,r,.15,bt,hh,glaze,.61)
    panel(u-.04,u+.04,.18,bt,hh,0xd1d0bf)
    if(!dorm)panel(l,r,.195,bt+hh*.72,.075,0xd3d6ca)
    if(dorm&&k>0&&i%3!==0){
     slab(u,.51,step-.22,.99,y+.04,.16,shell)
     slab(u,.91,step-.26,.13,y+.19,.73,0xe8dac8)
     slab(u,.93,step-.21,.15,y+1.04,.08,slate)
    }
   }
  }
  for(let j=0;j<=bays;j++){
   if(j%3!==0&&dorm&&j!==bays)continue
   let strong=(j%4===0||j===bays)
   slab(.5+step*j,.25,strong?.77:.32,strong?.77:.4,.3,h-.44,strong?chalk:shell)
  }
  if(len>25){
   let u=len*.5
   slab(u,.53,5.1,.4,.35,3.33,glass)
   for(let dx of [-2.5,0,2.5])slab(u+dx,.76,.15,.24,.34,3.35,shell)
   slab(u,1.47,6,3.3,3.68,.33,white)
   for(let j=0;j<3;j++)slab(u,1.3,6-j*.35,3.6-j*.68,.16+j*.16,.17,stone)
  }
  if(len>=26){
   for(let u=10;u<len-7;u+=32){
    const x=a[0]+dx*u-dz*5,z=a[1]+dz*u+dx*5
    if(!inside(x,z,p))continue
    slab(u,-5,6,5,h,2.45,shell)
    slab(u,-5,6.65,5.59,h+2.42,.28,chalk)
    slab(u,-5,5.9,4.85,h+2.71,.1,slate)
    if(!dorm)for(let j=0;j<4;j++)slab(u+j*1.3-2,-5,1.1,3,h+2.84,.27,0x849a9d)
   }
  }
 })
}
const block=(x,z,w,d,f,s=0,t=0,n='')=>building(rect(x,z,w,d,t),f,s,n,s===1?3.29:3.85)
function library(){
 protect(rect(835,1243,81,48),.66)
 box(835,1242,80,47,0,15.3,chalk,0,0xbcc0b8)
 box(835,1226,36.8,22,0,69.9,brick,0,slate)
 for(let s of [-1,1]){
  let x=835+s*9.27
  box(x,1226,9.9,24,.3,73.4,white)
  box(x,1226,10.25,24.4,73.6,.34,chalk)
  disc(x,1226,.105,74,5,slate,8)
  for(let side of [-1,1]){
   let z=1226+side*11.04
   for(let j=0;j<16;j++){
    let y=7.65+j*3.71
    if(s>0)for(let dx of [-16.4,-12.65,-8.7,-4.85,-1.1,2.6,6.45,10.3,14.12,16.9]){
     box(835+dx,z,3.35,.12,y,2.2,pick(panes))
     box(835+dx,z+side*.083,.085,.15,y,2.2,shell)
     box(835+dx,z+side*.085,3.36,.16,y+1.57,.061,shell)
    }
    for(let u of [-2.05,0,2.05]){
     box(x+u,z+side*1.03,1.23,.13,y-.63,3.71,0x9a4635)
     box(x+u,z+side*1.12,1.1,.09,y,2.23,pick(panes))
    }
    if(s>0)box(835,z+side*.12,37,.21,y+2.26,.17,shell)
   }
   if(s>0)for(let j=-4;j<=4;j++)box(835+j*4.45,z+side*.24,.25,.36,15,51.5,chalk)
   if(s>0)box(835,z+side*.11,36.85,.28,66.45,3.1,0x394e57)
   if(s>0)box(835,z+side*.23,37.4,.69,69.45,.68,white)
   box(x,z+side*1.12,1.48,.2,69.35,1.54,0x6d8a7e)
  }
  let tx=835+s*18.42
  for(let i=0;i<16;i++)for(let j=0;j<5;j++)box(tx,1217+j*4.49,.2,3.6,7.6+i*3.71,2.32,pick(panes))
  for(let j of [-10,-6,0,6,10])box(tx,1226+j,.73,1.45,0,70,white)
  box(tx,1226,.81,23,69.55,.65,chalk)
  for(let z of [1218.52,1265.53]){
   box(835+s*26,z,26,.35,.34,14.1,brick)
   for(let j=0;j<3;j++)for(let k=0;k<7;k++){
    box(835+s*(14.9+k*3.64),z,3.39,.59,1.25+j*4.55,2.69,pick(panes))
    box(835+s*(14.9+k*3.64),z,.11,.65,1.25+j*4.55,2.69,shell)
   }
   for(let j=0;j<4;j++)box(835+s*26,z,27,.89,.55+j*4.57,.55,white)
   for(let k of [13.35,21,32.1,39.13])box(835+s*k,z,1.25,1.33,0,15.9,white)
  }
  for(let k=0;k<13;k++)box(835+s*40,1220+k*3.6,.6,.4,.6,14.4,chalk)
  for(let j=0;j<3;j++){
   box(835+s*40,1242,.39,45,.9+j*4.7,3.25,glass)
  }
  box(835+s*49,1241,18,8,6.5,3.31,shell)
  box(835+s*49,1241,18,8.3,7.14,2.05,glass)
 }
 for(let i of [-1,1]){
  for(let k=0;k<8;k++){
   box(835+i*(15+k*3.35),1266.16,.105,.16,1,13.2,shell)
  }
  for(let j=0;j<3;j++)box(835+i*26,1266.07,25,.16,3.1+4.55*j,.11,white)
  for(let k=0;k<3;k++)box(835+i*(17.6+2.7*k),1267.2,.18,2,.62,12.7,white)
 }
 for(let i=-3;i<=3;i++){
  box(835+i*2.48,1266.55,2.39,.22,4.25,2.62,0x263f4c)
  box(835+i*2.48,1266.73,.06,.08,4.25,2.62,trim)
 }
 box(835,1265.6,26,.68,.5,14.5,0x345466)
 for(let i=-9;i<=9;i++)box(835+i*1.38,1266,.085,.21,1,13.6,0xbac3b7)
 for(let i=0;i<5;i++)box(835,1266,26,.23,1+i*2.91,.12,0xc1c4b6)
 for(let i=0;i<19;i++)box(835,1271.2,39-i*.39,14-i*.62,.33+i*.205,.208,i%2?0xcabdac:0xd0c3b2)
 for(let i of [-1,1]){
  box(835+i*16.4,1267.5,2,3,.6,12.85,brick)
  for(let j=0;j<4;j++)box(835+i*(4+j*3),1268,1.03,1.1,4,10.19,0x80523f)
  box(835+i*29,1243,15,30,15.31,.68,0xc9cfc8)
  line(rect(835+i*29,1243,15,30),.55,16,white,true,.55)
 }
 box(835,1267.2,34,6.92,14.1,1.24,white)
 box(835,1242,81,48,15.22,.51,chalk,0,0xc1c6bb)
 line(rect(835,1242,80,47),.56,15.79,white,true,.79)
 for(let j=0;j<3;j++)box(835,1245+j*6,20,4,15.77,1.4,0x93aaad)
}
library()
for(const [id,f,s,n] of [
 [759,5,0,'生物楼 B'],[760,5,0,'生物楼 A'],[761,5,0,'生物楼 C'],
 [810,5,0,'教学楼 · 主楼'],[777,4,0,'教学楼 A'],[776,4,0,'教学楼 C'],[815,4,2,'教学楼 B'],[814,4,2,'教学楼 D'],
 [812,4,0,'教学楼 E'],[813,4,0,'教学楼 F'],[811,4,0,'教学楼 G'],
 [754,5,3,'化学楼'],[755,5,2,'信息楼'],[674,5,3,'工程楼'],
 [740,5,2,'文经楼 · 连廊'],[742,5,2,'文经楼 A'],[739,5,2,'文经楼 B'],[741,5,2,'文经楼 C'],[737,3,3,'美术馆'],[738,2,3,'学术会馆']
]){
 building(P[id],f,s,n)
 if(id===814||id===815){
  const x=id===814?1073:969
  box(x,1300,13,13,16,1.45,chalk,0,glass)
  for(let k=-5;k<=5;k+=2.5)box(x+k,1300,.21,13,17.46,.12,shell)
  box(x-32,1298,23,7,4.1,3.9,glass)
  box(x-32,1298,23,7.55,8,.35,white)
 }
 if(id===810||id===759){
  const x=id===810?994:731,z=id===810?1242:1240,w=id===810?170:95
  box(x,z,w,12,19.92,1.1,slate,0,0x8ca6a3)
  for(let i=-w/2;i<w/2;i+=3.3)box(x+i,z,.19,12.2,21.02,.23,shell)
 }
}
building([[416,1123],[506,1123],[506,1219],[416,1219],[416,1201],[486,1201],[486,1143],[435,1143],[435,1200],[416,1200]],6,2,'科技楼')
block(584,955,42,25,5,2,0,'博学楼')
block(582,1001,46,30,4,3,0,'食品楼')
block(654,883,44,20,4,3,0,'知行楼')
block(1304,888,63,32,3,2,0,'校医院')
block(1240,874,26,32,3,3,0,'专家楼')
block(1148,829,50,24,3,3,0,'润兴餐厅 · 国学研究院')
for(let [i,x,z,w,t=0] of [
 [1,1155,784,57],[2,1161,734,63],[3,1042,835,69],[4,1043,785,73],[5,1049,730,78],[6,1049,671,78],[7,1046,618,73],[8,1032,569,67],
 [19,1046,516,58,-.68],[18,1103,468,58,-.68],[11,1302,815,60],[12,1289,753,82],[13,1287,721,84],[14,1280,579,91],
 [15,1245,525,64,-.68],[16,1212,487,64,-.68],[17,1173,433,60,-.68],[9,1151,601,59],[10,1142,549,61],[20,971,583,51,-.68],[21,926,620,51,-.68]
])block(x,z,w,16,6,1,t,'东苑 '+i+' 号公寓')
building([[1121,636],[1175,636],[1175,695],[1121,695],[1121,667],[1135,667],[1135,678],[1162,678],[1162,650],[1121,650]],3,3,'博爱餐厅')
block(1280,655,74,55,3,2,0,'海都餐厅')
block(1280,655,40,21,4,2)
for(let [i,top,bottom,end] of [[1,995,1030,34],[2,1073,1106,35],[3,1203,1238,39]]){
 const p=[[-46,top],[end,top],[end,top+14],[-29,top+14],[-29,bottom],[end-4,bottom],[end-4,bottom+14],[-46,bottom+14]]
 if(i===3)p.splice(-1,0,[-29,bottom+14],[-29,1274],[-15,1284],[-23,1297],[-46,1284])
 building(p,6,1,'西苑 '+i+' 号公寓',3.38)
}
block(81,1019,55,46,3,3,0,'西苑餐厅')
block(82,1084,37,34,3,2,0,'西苑文体教学活动中心')
block(161,1009,63,21,4,2,0,'办公服务楼')
block(201,1020,32,19,4,2,.49)
disc(220,1030,12,0,12,chalk,28);disc(220,1030,12.45,12,.42,shell)
for(let i=0;i<3;i++)disc(220,1030,12.11,1.5+i*3.6,2.2,glass,32)
block(19,1286,129,18,3,3,-.859,'沿街商业楼')
disc(15,1290,11,0,13,chalk);disc(15,1290,11.4,13,.4,stone)
for(let i=0;i<5;i++)line(oval(83,1150,13+i*1.78,13+i*1.78,60).slice(3,51),1.8,.42+i*.36,0xe5cec0,false,.43)
for(let [x,z] of [[160,1096],[222,1079],[190,1109],[140,1151]])road([[123,1112],[x,z],[173,1145]],2.45)
// Additional service buildings and the two approaches to the pedestrian underpass.
block(383,1140,12,44,3,2,0,'动物医院')
block(383,1193,12,35,3,3,0,'海润农大检测')
block(1294,548,15,12,1,2,0,'水泵房')
flush('温室')
box(980,614,21,12,.3,4.2,0x88aaa2)
for(let j=-3;j<=3;j++)box(980+3*j,614,.24,12.2,.31,4.38,white)
protect(rect(980,614,22,13),.3)
flush('东苑与西苑 · 地下通道入口')
for(const [x,z,t] of [[291,1033,.21],[384,1069,.25]]){
 protect(rect(x,z,23,8,t),.17)
 box(x,z,23,8,.4,.22,stone,t)
 for(let i=0;i<12;i++){
  let u=(i-5.5)*1.66
  box(x+u*cos(t),z+u*sin(t),1.68,6,.63,.09,0x363b38+i*0x0a0908,t)
 }
 for(let side of [-1,1])box(x-side*sin(t)*3.46,z+side*cos(t)*3.46,23,.61,.62,1.3,white,t)
}
flush('文体馆')
let stadiumRoof=clean(P[750])
protect(stadiumRoof,.5)
base(stadiumRoof,0,16,0xe3d8c5)
for(let j=0;j<3;j++)line(stadiumRoof,.46,1.7+j*4.7,glass,true,3.1)
line(stadiumRoof,2.9,15.7,white,true,1.2)
base(stadiumRoof,16.1,.72,0x91a7a6)
for(let j=-10;j<=10;j++){
 let h=4.5*(1-(j/11)**2)
 box(654+j*2.55,945,2.68,64,16.45,h+.6,0x9baead)
 box(654+j*2.55,945,.16,64,17.07+h,.19,0xbacdc4)
}
flush('体育场 · 看台')
function track(r){
 let p=[]
 for(let i=0;i<=40;i++)p.push([838+r*cos(pi+i*pi/40),768+r*sin(pi+i*pi/40)])
 for(let i=0;i<=40;i++)p.push([838+r*cos(i*pi/40),853+r*sin(i*pi/40)])
 return p
}
function soccer(x,z,w,d){
 const ink=0xfef6d9
 for(let i=0;i<14;i++)box(x,z-d/2+(i+.5)*d/14,w,d/14,.49,0,i%2?0x65a969:0x76b672)
 line(rect(x,z,w-2,d-2),.32,.53,ink,true)
 line(oval(x,z,9),.28,.53,ink,true)
 box(x,z,w-2,.28,.53,0,ink)
 disc(x,z,.57,.56,0,white)
 for(let s of [-1,1]){
  const end=z+s*(d/2-1)
  for(let [ww,dd] of [[39,16],[18,5.6]])line(rect(x,end-s*dd/2,ww,dd),.3,.53,ink,true)
  disc(x,end-s*11,.37,.53,0,white)
  for(let a of [-4,4])box(x+a,end,.16,.16,.5,2.55,white)
  box(x,end,8,.18,3,.2,white)
  for(let i=-4;i<=4;i+=.5)box(x+i,end+s*1,.042,2,2.94,.08,white)
 }
}
protect(track(61));base(track(57),.32,.036,0x79a99b)
base(track(48),.36,.03,0xc96753)
base(track(36),.4,.023,0x609558)
for(let i=0;i<=8;i++)line(track(36+i*1.44),.14,.46,0xffebcf,true)
for(let i=0;i<9;i++)box(795,849-i*1.61,11,.16,.48,0,white)
soccer(838,811,69,105)
for(let s of [-1,1]){
 for(let i=0;i<13;i++){
  let x=838+s*(50.4+i*.97)
  box(x,810,1,94,0,1.1+i*.62,i%5===4?chalk:0xb8bab5)
  for(let j=0;j<6;j++)box(x,772+j*15,1,13.2,1.1+i*.62,.4,[0x6a959d,0xe3c393,0xd57b69][j%3])
 }
 for(let j=0;j<8;j++)box(838+s*62,767+j*12,.68,.89,8.2,5.1,chalk)
 box(838+s*57,810,14,95,13.3,.71,chalk)
 box(838+s*50,810,.43,95,13.23,1.08,brick)
 for(let j=0;j<10;j++){
  const p=track(50+j*1.06)
  for(let arc of [p.slice(1,40),p.slice(42,59),p.slice(64,81)])line(arc,1.2,0,j%4===0?shell:0xb6b8af,false,j*.69+1)
 }
 box(838+s*9,911,3,3,0,13,brick)
 box(838+s*9,911,3.5,3.5,13,.65,white)
}
box(838,916,16,13,.33,.1,walk)
for(let y=0;y<4;y++)box(838,910-y*1.2,14,1.3,.36,.16+y*.11,shell)
for(let x of [778,898])for(let z of [749,872]){
 disc(x,z,.52,0,23,slate,8,.21)
 box(x,z,6,.5,22.7,2.95,slate)
 for(let i=-2;i<=2;i++)for(let j=0;j<2;j++)box(x+i,z+(z>810?-.32:.32),.79,.35,23+j*1.24,.88,chalk)
}
flush('东苑球场')
base(rect(1283,1030,108,120),0,.38,0x599684);protect(rect(1283,1030,108,120))
soccer(1270,1030,71,108)
function court(x,z,tennis=false,a=0){
 const w=tennis?13:15,d=tennis?25:28
 const draw=(u,v,W,D,y,h,c)=>box(x+u*cos(a)-v*sin(a),z+u*sin(a)+v*cos(a),W,D,y,h,c,a)
 protect(rect(x,z,w+1,d+1,a))
 draw(0,0,w+1.9,d+2,.4,0,tennis?0x729f8a:0x85aaa1)
 draw(0,0,w,d,.42,0,tennis?0x51988d:0xc37965)
 line(rect(x,z,w-.5,d-.5,a),.145,.46,white,true)
 draw(0,0,w,.14,.47,0,white)
 if(tennis){
  for(let i of [-1,1]){
   draw(i*4.5,0,.12,d,.49,0,white);draw(0,i*6.5,9,.12,.49,0,white)
  }
  draw(0,0,.12,13,.49,0,white);draw(0,0,w,.09,.49,.97,shell)
 }else{
  line(oval(x,z,2,2,16),.16,.49,white,true)
  for(let s of [-1,1]){
   draw(0,s*11,5,5.7,.44,0,0xe3a27f);draw(0,s*14,.21,.21,.42,3.63,0x43666a)
   draw(0,s*13.6,1.95,.12,3.5,1.01,white)
   let p=oval(0,0,6.42,6.42,28).slice(0,15).map(([u,v])=>[x+u*cos(a)-s*(12.6-v)*sin(a),z+u*sin(a)+s*(12.6-v)*cos(a)])
   line(p,.135,.46,white)
  }
 }
}
for(let i=0;i<5;i++)for(let j=0;j<4;j++)court(920+i*17.5,726+j*33)
for(let i=0;i<4;i++)for(let j=0;j<2;j++)court(928+i*15,659+j*27,true)
for(let i=0;i<3;i++)for(let j=0;j<3;j++)court(701+i*18,849+j*31)
for(let i=0;i<6;i++)court(1244+i*15,948,true)
for(let i=0;i<3;i++)court(-31+i*18,1145)
for(let i=0;i<2;i++)court(-30+i*32,1058,true,pi/2)
flush('虹子桥 · 白石栏')
function bridge(x,z,w,span,rise,n,a=0){
 const pos=(u,v)=>[x+u*cos(a)-v*sin(a),z+u*sin(a)+v*cos(a)]
 const ht=v=>.53+rise*(1-(v*2/span)**2)
 protect(rect(x,z,w,span,a),.17)
 const step=span/32
 for(let j=0;j<32;j++){
  let v=-span/2+step*j,b=v+step,y=ht(v),h=ht(b)
  const pt=(u,v,dy=0)=>point(pos(u,v),ht(v)+dy)
  face(pt(-w/2,v),pt(-w/2,b),pt(w/2,b),pt(w/2,v),shell)
  for(let s of [-1,1]){
   let u=w/2*s
   const low=v=>Math.max(.15,ht(v)-.6-(v*2/span)**4*rise)
   let vs=[point(pos(u,v),low(v)),point(pos(u,b),low(b)),pt(u,b),pt(u,v)]
   if(s>0)vs.reverse()
   face(...vs,chalk)
  }
  for(let i=0;i<=n;i++){
   let u=(w-.42)*(i/n-.5)
   if(j%2===0||j===31){
    box(...pos(u,v),.41,.42,y-.1,1.54,white,a)
    disc(...pos(u,v),.33,y+1.41,.31,chalk,8,.13)
   }
   for(let [hh,d] of [[.03,.23],[.52,.13],[1.05,.19]]){
    for(let s of [-1,1]){
     let U=u+s*.15
     let vs=[pt(U,v,hh),pt(U,v,hh+d),pt(U,b,hh+d),pt(U,b,hh)]
     if(s<0)vs.reverse()
     face(...vs,white)
    }
    face(pt(u-.15,v,hh+d),pt(u-.15,b,hh+d),pt(u+.15,b,hh+d),pt(u+.15,v,hh+d),white)
   }
  }
 }
}
bridge(834,1454,42,34,2.3,5)
bridge(1060,1141,4.9,34,5,1,.6)
bridge(670,1130,4.8,22,2.6,1,-.6)
flush('青岛农业大学 · 校名石')
box(833,1510,28,2.1,.1,.94,0xbdb3a1)
for(let i=0;i<6;i++){
 const x=833+(i-2.5)*4.55
 box(x,1510,2.62,1.4,.86,2.49,0xf4e6d2)
 const paths=glyphs[i],holes=paths.filter(p=>area(p)>0)
 for(let p of paths.filter(p=>area(p)<0)){
  const loops=[p,...holes.filter(q=>inside(...q[0],p))].map(q=>q.map(([u,v])=>new T.Vector2(x+(u-474)*.00234,2.16+(v-303)*.00212)))
  const triangles=T.ShapeUtils.triangulateShape(loops[0],loops.slice(1)),pts=loops.flat()
  for(let tri of triangles){
   const [a,b,c]=tri.map(j=>[Math.fround(pts[j].x),Math.fround(pts[j].y),1510.71])
   if(Math.abs(area([a,b,c]))>1e-10)face(a,b,c,null,0xb52e21)
  }
 }
}
for(let z of [1333,1387,1417]){
 for(let s of [-1,1]){
  box(834+s*48,z,9,19,.37,.46,stone)
  box(834+s*48,z,8,18,.85,.13,0x699657)
 }
}
function pavilion(x,z,r){
 for(let i=0;i<8;i++){
  let t=i*pi/4
  const u=x+r*.96*cos(t),v=z+r*.96*sin(t)
  if(i!==6){
   const a=[u,v],b=[x+r*.96*cos(t+pi/4),z+r*.96*sin(t+pi/4)]
   link(a,b,.12,2.29,.16,chalk)
   for(let j=0;j<5;j++)disc(...mix(a,b,j/5),.06,1.56,.79,0x965339,6)
  }
 }
 disc(x,z,r+.4,.29,1.11,shell,8)
 disc(x,z,r,1.4,.24,white,8)
 for(let [a,b] of oval(x,z,r*.77,r*.77,8)){
  disc(a,b,.23,1.6,3.85,0x974331,8)
  disc(a,b,.32,1.63,.5,shell,8)
  disc(a,b,.38,5,.42,brick,8)
 }
 disc(x,z,r*1.14,5.33,.33,0x834730,8)
 disc(x,z,r*1.16,5.66,.74,0xbc5d3b,8,r*.73)
 disc(x,z,r*.73,6.4,1.16,0xc86d43,8,r*.19)
 disc(x,z,r*.2,7.56,1.39,0x934429,8,.06)
}
flush('怡心亭 · 知音广场')
for(let i=0;i<2;i++)box(985+i*2,1039,.19,14,1.26,.86,white)
pavilion(986,1049,5.18);box(986,1039,3,15,.45,.85,shell)
pavilion(1103,1174,4);pavilion(163,1111,4.2)
for(let k=0;k<21;k++){
 const t=pi*1.05+pi*.92*k/20
 disc(1014+cos(t)*23,1006+sin(t)*23,.33,.49,4.47,white,8)
}
for(let r of [21,23,25])line(oval(1014,1006,r,r,64).slice(33,64),.36,4.95,white,false,.43)
for(let [x,z] of [[1014,1006],[835,1175]]){
 disc(x,z,7,.46,.48,white)
 disc(x,z,6.5,.94,.04,water)
 for(let j=0;j<15;j++){
  let t=j*tau/15
  disc(x+cos(t)*4,z+sin(t)*4,.12,1,1.5+rnd()*1.62,0xc2eee5,6,.04)
 }
 disc(x,z,.33,1,4.3,0xc2eee5,6,.1)
}
flush('园林 · 小品')
// Low hedges and paving separate the ceremonial axis from the gardens.
for(let side of [-1,1]){
 let x=834+side*51
 for(let i=0;i<4;i++){
  let z=1308+i*36
  box(x,z,8,17,.38,.43,stone)
  box(x,z,7.4,16,.81,.46,0x598437)
  for(let k=-3;k<=3;k++)box(x+side*2.45,z+k*2,1.8,1.8,1.26,.34,k%2?0xd97575:0xeaad83)
 }
 for(let k=0;k<9;k++)box(833+side*10,1527+k*15,1.5,13,.31,.84,0x6c963a)
 for(let i=0;i<6;i++){
  let x=833+side*(9.5+i*2)
  box(x,1472,.44,.44,.09,.85,white)
 }
}
for(let [a,b] of [[[386,1448],[804,1444]],[[866,1440],[1344,1430]],[[1352,611],[1346,928]],[[-40,986],[215,987]],[[75,1234],[-80,1410]]]){
 const d=hypot(b[0]-a[0],b[1]-a[1])
 for(let k=0;k<d-4;k+=10)rows.push([mix(a,b,k/d),mix(a,b,(k+9)/d),0,9])
}
// Parked vehicles give the lecture blocks a human scale.
for(let [x,z,n,a] of [[700,1334,9,0],[920,1336,8,0],[431,1251,9,0],[1255,1190,9,0],[751,1209,4,0],[128,1033,8,0],[1261,912,6,0],[933,864,6,0]]){
 for(let j=0;j<n;j++){
  const u=x+j*4;protect(rect(u,z,3.7,6))
  if(j%5===2)continue
  const paint=[0xeae9dd,0x395266,0xebdfc8,0x9c4932,0x385353,0xc4bfb7][(j+z)%6]
  box(u,z,2.04,4.6,.3,.78,paint,a)
  box(u,z-.18,1.86,2.8,1.09,.54,0x344955,a)
  box(u,z-.19,1.83,2.28,1.62,.13,paint,a)
  for(let s of [-1,1])for(let v of [-1,1])box(u+s*.93,z+v*1.46,.34,.73,.04,.55,0x2a3438)
 }
}
function furniture(x,z){
 disc(x,z,.105,.14,4.95,0x45565a,7,.073)
 disc(x,z,.36,5,.38,0xf9edca,8,.31);disc(x,z,.45,5.38,.19,slate,8,.12)
}
for(let i=0;i<7;i++)for(let s of [-1,1]){
 let x=834+s*36,z=1307+i*20
 furniture(x,z)
 box(x,z+4,.82,3,.4,.42,slate)
 box(x,z+4,.91,3,.82,.13,0x985d38)
 box(x+s*.41,z+4,.13,3,.95,.42,0xac7647)
}
for(let k=0;k<6;k++)for(let s of [-1,1])furniture(833+s*14,1498+k*37)
for(let i=0;i<7;i++)for(let s of [-1,1]){
 let x=835+s*25
 box(x,1280+i*.5,.82,.82,0,1.43,white)
}
disc(835,1291,2.7,.33,.83,shell,8);disc(835,1291,.11,1.15,15,slate,12,.066)
function blob(x,z,y,w,d,h,c,steps=7){
 let a=rnd()*.5,top=[x+w*(rnd()-.5)*.44,y+h,z],low=[x,y-h*.94,z],ring=[]
 for(let i=0;i<steps;i++){
  let t=a+i*tau/steps,q=.87+rnd()*.24
  ring.push([[x+cos(t)*w*q,y-h*(.15+rnd()*.32),z+sin(t)*d*q],[x+cos(t+.22)*w*q*.87,y+h*(.29+rnd()*.26),z+sin(t+.22)*d*q*.87]])
 }
 for(let i=0;i<steps;i++){
  let [l,t]=ring[i],[m,u]=ring[(i+1)%steps]
  face(l,m,low,null,tint(c,.59));face(l,t,u,m,tint(c,.88+rnd()*.14));face(t,top,u,null,tint(c,1+rnd()*.19))
 }
}
for(let i=0;i<30;i++)blob(974+rnd()*11,1024+rnd()*8,2+rnd()*3,1+rnd()*2,2,2+rnd()*3,pick([0xa09985,0x817f72,0xc1b5a2]))
const trees=[],used=new Set()
function canPlant(x,z,gap=2){
 if(!inside(x,z,east)&&!inside(x,z,west))return false
 for(let [x0,z0,x1,z1,p] of avoid){
  if(x<x0||x>x1||z<z0||z>z1)continue
  if(inside(x,z,p)||inside(x-gap,z,p)||inside(x+gap,z,p)||inside(x,z+gap,p)||inside(x,z-gap,p))return false
 }
 for(let [a,b,w] of streets){
  if(x<Math.min(a[0],b[0])-w-gap||x>Math.max(a[0],b[0])+w+gap||z<Math.min(a[1],b[1])-w-gap||z>Math.max(a[1],b[1])+w+gap)continue
  const u=b[0]-a[0],v=b[1]-a[1],t=Math.min(1,Math.max(0,((x-a[0])*u+(z-a[1])*v)/(u*u+v*v)))
  if(hypot(a[0]+t*u-x,a[1]+t*v-z)<w+gap)return false
 }
 return true
}
function plant(x,z,size,id,force=false){
 let a=Math.floor(x/5),b=Math.floor(z/5),key=a*1024+b
 if(z>1467&&Math.abs(x-833)<18&&!force)return
 if(!force&&(used.has(key)||!canPlant(x,z,size>1?2.4:1.32)))return
 used.add(key);trees.push([x,z,size,id,rnd()*tau]);shade.push([x,z,size*4.8])
}
for(let [a,b,offset,d] of rows){
 const len=hypot(b[0]-a[0],b[1]-a[1]),n=Math.floor(len/d),u=offset/len,kind=pick([1,2,3,0,4])
 for(let j=0;j<n;j++){
  const [x,z]=mix(a,b,(j+.5)/n)
  plant(x-(b[1]-a[1])*u,z+(b[0]-a[0])*u,.85+rnd()*.3,kind)
 }
}
for(let s of [-1,1]){
 for(let j=0;j<23;j++)plant(833+s*23.2,1484+j*9.5,1.06+rnd()*.23,1,true)
 for(let j=0;j<18;j++)plant(834+s*62.5,1298+j*8,.77+rnd()*.3,4)
 for(let j=0;j<20;j++)plant(834+s*36,1160+j*2.5,.42,6)
 for(let j=0;j<11;j++)plant(834+s*47,1310+j*11,.71,4,true)
}
for(let [x,z,rx,rz,n] of [
 [802,1019,170,96,1100],[1152,1016,79,132,590],[1164,1259,45,151,320],[596,1260,57,158,455],[470,1058,71,51,131],[730,1369,54,41,158],[999,1367,108,33,202],[188,1105,84,47,178],[967,985,49,81,123],[621,1088,71,29,89]
]){
 for(let i=0;i<n;i++){
  let a=x+rx*(rnd()*2-1),b=z+rz*(rnd()*2-1)
  if(((a-x)/rx)**2+((b-z)/rz)**2>1)continue
  let bloom=sin(a*.068)+cos(b*.073)>1.15
  plant(a,b,.52+rnd()*.87,bloom?pick([5,6,7]):pick([0,1,1,2,3,4,8]))
 }
}
for(let i=0;i<3700;i++){
 let x=rnd()*1420-54,z=420+rnd()*1030
 plant(x,z,.6+rnd()*.69,pick([0,1,2,3,4,5,8]))
}
for(let [x,z] of lake)plant(x+Math.sign(x-1009)*4,z+Math.sign(z-1095)*5,.8+rnd()*.36,9)
for(let i=0;i<21;i++)for(let j=0;j<2;j++)for(let s of [-1,1]){
 let x=833+s*(1.3+j*2.35+3*sin(i/20*pi)),z=1515+i*3.6
 blob(x,z,.49,1.41,2.13,.59,j?0x7c993b:0xae515d,5)
}
for(let x of [718,922,1025,1160,580,164])for(let i=0;i<79;i++){
 let a=x+sin(i*.115)*10,b=(x===164?1060:x===580?1140:x===718?989:x===922?941:x===1160?962:1337)+i*1.29
 if(canPlant(a,b,.51))blob(a,b,.63,1.7,1.6,.89,i%4?0x8dba46:0xe57c85,5)
}
flush('林木')
const foliage=[0x4d8550,0x678e46,0x84a747,0x387960,0x9bb74d,0xdf8293,0xf3b7bd,0xffe8d6,0x336d52,0x83ad56]
for(let k=0;k<foliage.length;k++){
 let c=foliage[k],bloom=k>=5&&k<8
 const h=bloom?4.13:5.5
 disc(0,0,.32,0,h+1.5,0x785942,7,.13)
 if(k===8){
  for(let j=0;j<4;j++)disc(0,0,3.14-j*.45,2+j*1.97,5.88,tint(c,.82+j*.09),9,.1)
 }else{
  blob(0,0,h+.8,3.3,3.07,3.1,c,8)
  for(let i=0;i<6;i++){
   let t=i*1.048,u=h+rnd()*1.33
   blob(cos(t)*2.13,sin(t)*2.13,u,1.85,1.95,1.8+rnd(),tint(c,.72+rnd()*.41),6)
   if(k===9)blob(cos(t)*3.25,sin(t)*3.25,h-1,1.14,1.18,3.44,c,6)
  }
  blob(.31,.3,h+2.64,2.56,2.67,2.12,tint(c,1.14),7)
 }
 let geo=flush('林木',true),subset=trees.filter(x=>x[3]===k)
 let group=new T.InstancedMesh(geo,mat,subset.length)
 let m=new T.Object3D()
 subset.forEach(([x,z,s,_,r],i)=>{
  m.position.set(x,0,z);m.rotation.y=r;m.scale.set(s,s*(.88+rnd()*.29),s)
  m.updateMatrix();group.setMatrixAt(i,m.matrix)
 })
 group.name=['榆','槐','榉','樟','银杏','海棠','樱花','玉兰','雪松','垂柳'][k]+' · 配景'
 group.castShadow=group.receiveShadow=true;scene.add(group)
}
return {scene,lake,shade,rimForShade:rim,count:trees.length}
}
