import {chromium} from 'playwright-core'
import {pathToFileURL} from 'node:url'
import fs from 'node:fs'
const browser=await chromium.launch({channel:'msedge',headless:true,args:['--enable-unsafe-swiftshader']})
try{
 const page=await browser.newPage({viewport:{width:1536,height:944},deviceScaleFactor:1.65})
 page.on('pageerror',console.error);page.on('console',msg=>console.log(msg.text().slice(0,320)))
 fs.mkdirSync('preview',{recursive:true})
 for(let id of process.argv.slice(2)){
  await page.goto('about:blank')
  await page.goto(pathToFileURL('青岛农业大学.html').href+(id==='home'?'':'#view='+id))
  await page.waitForSelector('#status',{state:'hidden',timeout:40000})
  await page.screenshot({path:'preview/'+id+'.jpg',quality:94})
  console.log(id,'saved')
 }
}finally{await browser.close()}
