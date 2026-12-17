// Offline gallery and contact print. No external webpage or account required.
import {chromium} from 'playwright-core'
import {pathToFileURL} from 'node:url'
const browser=await chromium.launch({channel:'msedge',headless:true})
try{
 const page=await browser.newPage({viewport:{width:1320,height:960}})
 const errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 page.on('requestfailed',r=>errors.push(r.url()))
 await page.goto(pathToFileURL('春日影集.html').href)
 const loaded=async()=>page.waitForFunction(()=>[...document.images].every(x=>!x.hasAttribute('src')||x.complete&&x.naturalWidth>0),null,{timeout:15000})
 await loaded()
 const count=await page.locator('#grid button').count()
 if(count!==21)throw Error('Gallery count '+count)
 for(const button of await page.locator('#sites button').all()){
  await button.click();await loaded()
  console.log(await button.textContent(),await page.locator('#photo').evaluate(e=>[e.naturalWidth,e.naturalHeight]))
 }
 await page.locator('#sites button').first().click()
 await page.locator('#filters button').nth(2).click()
 if(await page.locator('#grid button').count()!==5)throw Error('West')
 await page.locator('#grid button').first().click()
 await page.keyboard.press('ArrowRight');await loaded()
 console.log('Next',await page.locator('#cap').textContent())
 await page.keyboard.press('Escape')
 await page.locator('#filters button').first().click()
 await page.setViewportSize({width:390,height:854})
 console.log('Mobile width',await page.evaluate(()=>document.documentElement.scrollWidth))
 if(errors.length)throw Error(errors.join(','))
 const show=async (name,ids,cols,w,title)=>{
  await page.setViewportSize({width:w,height:800})
  await page.evaluate(({ids,cols,title})=>{
   const rows=ids.map(n=>{const b=[...document.querySelectorAll('#grid button')].find(e=>e.querySelector('img').getAttribute('src')==='spring/'+n+'.jpg')
    return '<figure><img src="'+b.querySelector('img').src+'"><figcaption><span>'+n+'</span>'+b.querySelector('img').alt+'</figcaption></figure>'})
   document.body.innerHTML='<style>body{background:#f6f4ec;padding:17px 20px 10px}article{display:grid;grid-template-columns:repeat('+cols+',1fr);gap:6px 10px}figure{margin:0}figure img{display:block;width:100%;aspect-ratio:1;object-fit:cover}figcaption{font:500 15px/2.5 Microsoft YaHei;color:#244236}figcaption span{color:#ac523b;font:italic 15px Georgia;margin-right:12px}header{padding:0 0 15px;margin-bottom:15px}strong{font:600 25px SimSun;letter-spacing:.08em}header span{letter-spacing:2px}</style><header><strong>'+title+'</strong><span>QAU　/　BLENDER　·　CYCLES</span></header><article>'+rows.join('')+'</article>'
  },{ids,cols,title})
  await loaded()
  await page.locator('body').screenshot({path:'spring/'+name+'.jpg',quality:95})
 }
 await show('preview',[12,17,10,21,30,16],3,1200,'青岛农业大学　·　城阳校区')
 await page.goto('about:blank');await page.goto(pathToFileURL('春日影集.html').href)
 await show('index',[12,30,21,17,25,18,19,24,26,20,29,22,14,10,11,13,15,16,23,27,28],3,1080,'春在农大　·　取景索引')
 console.log('PASS')
}finally{await browser.close()}
