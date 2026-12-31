const {chromium}=require('playwright');
(async()=>{const browser=await chromium.launch({headless:true});try{
 const page=await browser.newPage({viewport:{width:1640,height:1192},deviceScaleFactor:3});
 for(const mat of ['AL_4mm','PMMA_8mm']){
 const file=require('path').join(__dirname,'P10_Factory','01_工艺标注_禁切','P10_'+mat);
 await page.goto(require('url').pathToFileURL(file+'.svg').href);
 await page.locator('svg').screenshot({path:file+'.png'});
 }
}finally{await browser.close()}})();
