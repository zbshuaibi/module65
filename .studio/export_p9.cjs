const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try{const p=await browser.newPage({viewport:{width:1640,height:1192},deviceScaleFactor:3})
for(let n of ['AL_4mm','PMMA_8mm']){
let path=process.cwd()+'/K65_Palm_P9_Hex/P9_Factory/01_工艺标注_禁切/P9_'+n
await p.goto('file://'+path+'.svg')
await p.locator('svg').screenshot({path:path+'.png'}); console.log(n,await p.locator('svg').boundingBox())
}}finally{await browser.close()}})()
