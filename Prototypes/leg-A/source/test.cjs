const fs=require('fs'),path=require('path'),dir=path.resolve(__dirname,'..'),pw=require(path.resolve(dir,'../../.render/node_modules/playwright-core'));
(async()=>{
 const browser=await pw.chromium.launch({executablePath:process.env.CHROME,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:1180,height:820}});let errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('file://'+dir+'/Q01-viewer.html');await page.waitForTimeout(800);
 console.log(errors,await page.locator('#tauk').innerText());
 await page.screenshot({path:dir+'/review/preview.png'});
 await page.locator('#build').click();await page.waitForTimeout(350);await page.locator('#play').click();
 for(const t of [0,2.3,3.9,4.6,5.5,6.7,8]){
  await page.locator('#progress').evaluate((el,t)=>{el.value=t;el.dispatchEvent(new Event('input'))},t);
  await page.waitForTimeout(180);await page.screenshot({path:dir+'/review/assembly-'+t+'.png'});
 }
 await page.locator('#pose').click();console.log('Errors',errors);
 if(errors.length||!(await page.locator('#tauk').innerText()).startsWith('0.258'))throw Error('check');
 } finally{await browser.close()}
})();
