// Manual readings on north.jpg. Centroid of a representative rectangle on the roof.
// Use the center of the original plan outline, not individual balcony extensions.
import fs from 'node:fs'
const json=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''))
const {x,z,half,size}=json('refs/north.json')
const {buildings}=json('cache/plan.json')
const pts=[[675,955],[693,844],[400,1061],[420,950],[439,843],[436,709],[415,596],[390,482],[655,510],[638,396],[1011,981],[979,866],[977,755],[948,478],[846,310],[760,227],[696,146],[543,255],[421,362]]
const fitted=json('cache/fitted.json')
const rows=['公寓号,影像横像素,影像纵像素,原模型东m,原模型南m,影像东m,影像南m,原中心平面差m,调整后东m,调整后南m,调整后中心平面差m']
const errs=[]
pts.forEach(([u,v],j)=>{
 const b=buildings.find(b=>b.name==='东苑 '+(j+1)+' 号公寓')
 const [a,h]=[0,1].map(k=>b.p.reduce((s,p)=>s+p[k]/b.p.length,0))
 const e=x+(u/size-.5)*half*2,n=z+(v/size-.5)*half*2
 const diff=Math.hypot(a-e,h-n)
 const match=fitted.find(q=>q.name===b.name)
 const [px,pz]=[0,1].map(k=>match.p.reduce((s,p)=>s+p[k]/match.p.length,0))
 const gap=Math.hypot(px-e,pz-n)
 errs.push(gap)
 rows.push([j+1,u,v,...[a,h,e,n,diff,px,pz,gap].map(x=>x.toFixed(1))].join(','))
})
errs.sort((a,b)=>a-b)
console.log('min median max rms',errs[0],errs[9],errs.at(-1),Math.sqrt(errs.reduce((s,x)=>s+x*x,0)/errs.length))
fs.writeFileSync('交付/东苑公寓点位对照.csv','\uFEFF'+rows.join('\r\n')+'\r\n')

