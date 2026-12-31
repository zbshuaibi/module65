const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try{
let p=await browser.newPage({viewport:{width:1280,height:760}});p.on("pageerror",e=>console.log(e));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+process.cwd()+'/K65_R4/K65.html');await p.waitForTimeout(450);await p.screenshot({path:'.studio/html4.png'});await p.locator('#ends').click();console.log(await p.locator('#hint').innerText());await p.waitForTimeout(350);await p.screenshot({path:'.studio/exp4.png'});await p.locator('.row').nth(11).locator('button').last().click();console.log(await p.locator('#hint').innerText());await p.locator('#reset').click();console.log(await p.locator('#hint').innerText());
}finally{await browser.close()}})()
