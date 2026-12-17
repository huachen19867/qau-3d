import {build} from 'esbuild'
import fs from 'node:fs'
import {gzipSync} from 'node:zlib'
const js=await build({entryPoints:['src/light.mjs'],bundle:true,format:'iife',minify:true,write:false,legalComments:'inline'})
const uri=gzipSync(fs.readFileSync('cache/light.bin'),{level:8}).toString('base64')
const text=fs.readFileSync('src/light.html','utf8').replace('DATA_BLOCK',uri).replace('/* script */',()=>js.outputFiles[0].text.replaceAll('</script>','<\\/script>')).replace('<header>','<!--'+fs.readFileSync('../research/Three-LICENSE.txt','utf8')+'--><header>')
fs.writeFileSync('青农大-轻量浏览.html',text)
console.log('HTML bytes',Buffer.byteLength(text))
