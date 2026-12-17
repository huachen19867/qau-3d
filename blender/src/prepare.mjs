// Reuse the plan, landscaping coordinates and sports markings, with the architecture generated separately in Blender.
import fs from 'node:fs'
import path from 'node:path'
import {build} from 'esbuild'
const code=fs.readFileSync('../src/model.mjs','utf8').replaceAll('\r','')
 .replace('const scene=new','const buildings=[]; const scene=new')
 .replace('let seed=1951','let planes=0;let seed=1951')
 .replace('let p=area(poly)', 'if(!h)y+=((++planes*233)%127)*.00012;let p=area(poly)')
 .replace('[1,995,1030,34],[2,1073,1106,35],[3,1203,1238,39]', '[1,994,1034,31],[2,1074,1116,32],[3,1193,1233,40]')
 .replace('court(-30+i*32,1058','court(-30+i*32,1061')
 .replace('court(-31+i*18,1145','court(-31+i*18,1154')
 .replace('[1,1155,784,57],[2,1161,734,63]','[1,1157,786,58],[2,1162,740,62]')
 .replace('[7,1046,618,73],[8,1032,569,67]','[7,1044,628,73],[8,1032,577,67]')
 .replace('[11,1302,815,60],[12,1289,753,82],[13,1287,721,84]','[11,1301,803,60],[12,1289,749,82],[13,1287,704,84]')
 .replace('[15,1245,525,64,-.68],[16,1212,487,64,-.68]','[15,1253,500,64,-.68],[16,1218,468,64,-.68]')
 .replace('[1216,696],[1342,696]', '[1216,687],[1342,687]')
 .replace('[1000,641],[1100,641]','[1000,651],[1100,651]')
 .replace('[[-49,1190],[127,1188]','[[-49,1181],[127,1188]')
 .replace('[[-46,top]', '[[-49,top]').replace('[-46,bottom+14]', '[-49,bottom+14]')
 .replace('[-46,1284]','[-49,1284]')
 .replace(/for\(let arc of \[p\.slice[^\n]+/,'')
 .replace('for(let i=0;i<21;i++)for(let j=0;j<2;j++)','for(let i=0;i<0;i++)for(let j=0;j<2;j++)')
 .replace('for(let j=0;j<9;j++)box(833+side*10','for(let j=0;j<0;j++)box(833+side*10')
 .replace(/base\(rim,-19[\s\S]*?base\(east,/, 'base(east,')
 .replace('if(tag)flush(tag)','if(tag)flush(tag);const oldN=[V.length,C.length,I.length]')
 .replace('protect(p,.48)','buildings.push({p,floors,style,name:tag||name,level});protect(p,.48)')
 .replace('})\n}\nconst block=', '});V.length=oldN[0];C.length=oldN[1];I.length=oldN[2]\n}\nconst block=')
 .replace('library()\nfor(const [id','protect(rect(835,1243,81,48),.66)\nfor(const [id')
 .replace('bridge(834,1454,42,34,2.3,5)','protect(rect(834,1454,42,34))')
 .replace(/for\(let k=0;k<700;k\+\+\)\{[\s\S]*?\n\}/,'')
 .replace('return {scene,lake,shade','return {buildings,trees,streets,scene,lake,shade')
if(!code.includes('V.length=oldN'))throw Error('Plan hook')
const js=await build({stdin:{contents:code,resolveDir:path.resolve('../src')},bundle:true,format:'esm',write:false})
const moduleFrom=async b=>import('data:text/javascript;base64,'+Buffer.from(b.outputFiles[0].contents).toString('base64'))
const {createCampus}=await moduleFrom(js)
const {buildings,trees,streets,scene}=createCampus(),terrain=[]
for(const o of scene.children){
 if(o.isInstancedMesh)continue
 const g=o.geometry
 terrain.push({name:o.name,xyz:Array.from(g.attributes.position.array),rgb:Array.from(g.attributes.color.array),idx:Array.from(g.index.array)})
}
const ez=await build({entryPoints:['tools/package/src/lib/tree.js'],bundle:true,format:'esm',write:false,plugins:[{
 name:'headless',setup(b){b.onLoad({filter:/textures\.js$/},()=>({contents:'import {Texture} from "three";export const getLeafTexture=()=>new Texture(),getBarkTexture=getLeafTexture;',resolveDir:process.cwd()}))}
}]})
const {Tree}=await moduleFrom(ez)
const species=[]
for(const [i,preset] of ['Ash Medium','Oak Medium','Aspen Medium','Oak Small','Ash Large','Aspen Small','Ash Small','Oak Medium','Pine Medium','Ash Medium','Bush 1','Bush 2'].entries()){
 const tree=new Tree()
 tree.loadPreset(preset)
 tree.options.seed=1951+i*781
 let {branch,leaves}=tree.options
 if(branch.levels>2){
  branch.children[0]=Math.min(9,branch.children[0]);branch.children[1]=Math.min(5,branch.children[1]);branch.children[2]=Math.min(3,branch.children[2])
 }
 branch.segments={0:9,1:5,2:4,3:3}
 branch.sections={0:10,1:6,2:4,3:3}
 leaves.count=Math.min(leaves.count,14)
 leaves.size*=1.77
 if(i===9){branch.force.strength=-.2;branch.force.direction={x:0,y:1,z:0}}
 tree.generate()
 let parts=[tree.branchesMesh,tree.leavesMesh].map(o=>{
   let g=o.geometry
   return {xyz:Array.from(g.attributes.position.array),idx:Array.from(g.index.array),uv:Array.from(g.attributes.uv.array)}
 })
 species.push({parts,leaf:leaves.type,bark:tree.options.bark.type})
 console.log(preset,leaves.type,parts.map(p=>p.idx.length/3))
}
console.log('plan',buildings.length,trees.length,terrain.map(o=>o.name))
fs.mkdirSync('cache',{recursive:true})
fs.writeFileSync('cache/plan.json',JSON.stringify({buildings,trees,streets,terrain,species}))

