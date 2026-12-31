const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try {
const p=await browser.newPage({viewport:{width:1290,height:770}});
p.on('pageerror',err=>console.log('ERROR',err.message));p.on('console',m=>console.log(m.text().slice(0,200)))
const url='file://'+process.cwd()+'/K65_Palm/';
await p.goto(url+'Hook.html');await p.locator('main').screenshot({path:'K65_Palm/Hook.png'});
await p.goto(url+'Palm.html');await p.waitForTimeout(540);await p.screenshot({path:'.studio/pc.png'});
await p.getByText('挂钩特写',{exact:true}).click();await p.screenshot({path:'.studio/pp.png'});
await p.locator('#demo').click();await p.waitForTimeout(4500);console.log(await p.locator('#phase').innerText());await p.waitForTimeout(3300);console.log(await p.locator('#phase').innerText());
await p.getByText('爆炸',{exact:true}).click();await p.waitForTimeout(200);console.log(await p.locator('#hint').innerText());
} finally{await browser.close()}})()
