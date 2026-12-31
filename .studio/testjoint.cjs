const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try {
const p=await browser.newPage({viewport:{width:1290,height:770}});
p.on('pageerror',err=>console.log('ERROR',err.message));p.on('console',m=>console.log(m.text().slice(0,200)))
const url='file://'+process.cwd()+'/K65_Palm_P8/Review/';
await p.goto(url+'Joint.html');
await p.screenshot({path:'K65_Palm_P8/Review/Joint.png'});
await p.locator('#slide').press('Home');console.log(await p.locator('#status').innerText());
}finally{await browser.close()}})()
