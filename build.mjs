import {build} from 'esbuild'
import fs from 'node:fs'
const code=await build({entryPoints:['src/viewer.mjs'],bundle:true,minify:true,write:false,format:'iife',legalComments:'inline'})
const html=fs.readFileSync('src/page.html','utf8').replace('</head>','<!-- '+fs.readFileSync('research/Three-LICENSE.txt','utf8')+' -->\n</head>').replace('/* script */',()=>code.outputFiles[0].text.replaceAll('</script>','<\\/script>'))
fs.writeFileSync('青岛农业大学.html',html)
if(process.argv.includes('--web'))process.exit()
import {createCampus} from './src/model.mjs'
import {GLTFExporter} from 'three/examples/jsm/exporters/GLTFExporter.js'
globalThis.FileReader=class{
 async readAsArrayBuffer(blob){this.result=await blob.arrayBuffer();this.onloadend?.()}
}
const {scene,count}=createCampus()
scene.position.set(-640,0,-1020)
const buffer=await new GLTFExporter().parseAsync(scene,{binary:true,onlyVisible:true})
fs.writeFileSync('青岛农业大学.glb',new Uint8Array(buffer))
console.log('GLB',buffer.byteLength,'trees',count)
