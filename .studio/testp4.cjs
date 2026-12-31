const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try {
const p=await browser.newPage({viewport:{width:1290,height:770}});
p.on('pageerror',err=>console.log('ERROR',err.message));p.on('console',m=>console.log(m.text().slice(0,200)))
const url='file://'+process.cwd()+'/K65_Palm_P4/';
await p.goto(url+'Plan.html');await p.locator('main').screenshot({path:'K65_Palm_P4/Plan.png'});
await p.goto(url+'Palm.html');await p.waitForTimeout(540);await p.screenshot({path:'.studio/p4web.png'});
await p.locator('#linkbtn').click();await p.waitForTimeout(2350);console.log(await p.locator('#linkstage').innerText());
await p.waitForTimeout(3400);await p.screenshot({path:'.studio/p4joint.png'});console.log(await p.locator('#linkstage').innerText());
for(let label of ['沉孔','铝桥','托面','爆炸','组合','挂钩特写']){
 await p.getByText(label,{exact:true}).click();
 await p.waitForTimeout(220);
 console.log(await p.locator('#hint').innerText());
 if(label==='沉孔')await p.screenshot({path:'.studio/p4screw.png'});if(label==='爆炸')await p.screenshot({path:'.studio/p4exp.png'});
}
await p.locator('#demo').click();await p.waitForTimeout(4500);console.log(await p.locator('#phase').innerText());await p.waitForTimeout(3300);console.log(await p.locator('#phase').innerText());
} finally{await browser.close()}})()
