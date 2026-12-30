const path=require('path'),dir=path.resolve(__dirname,'../../Assembly'),pw=require(path.resolve(dir,'../../.render/node_modules/playwright-core'));
(async()=>{
 const browser=await pw.chromium.launch({executablePath:process.env.CHROME,args:['--enable-unsafe-swiftshader','--use-angle=swiftshader']});
 try{
 const page=await browser.newPage({viewport:{width:1340,height:860}});let errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('file://'+dir+'/V1-viewer.html');await page.waitForTimeout(800);
 const shot=async(n)=>{await page.waitForTimeout(220);await page.screenshot({path:dir+'/review/'+n+'.png'})};
 console.log(errors,await page.locator('#torque').innerText());
 await shot('overview');await page.locator('#open').check();await page.locator('#routes').check();await shot('electronics');
 await page.locator('#leg').click();await shot('leg');
 await page.locator('#build').click();await page.waitForTimeout(350);await page.locator('#play').click();
 for(const t of [0,1.6,3.5,7.9,10.94,12.25,13]){
  await page.locator('#progress').evaluate((el,t)=>{el.value=t;el.dispatchEvent(new Event('input'))},t);
  await shot('assembly-'+t)
 }
 if(await page.locator('#title').innerText()!=='Load and latch')throw Error('Missing final AA step');
 await page.locator('#whole').click();console.log('Errors',errors);
 if(errors.length||!(await page.locator('#torque').innerText()).startsWith('0.258'))throw Error('check');
 } finally{await browser.close()}
})();
