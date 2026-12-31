const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try {
const p=await browser.newPage({viewport:{width:1290,height:770}});
p.on('pageerror',err=>console.log('ERROR',err.message));p.on('console',m=>console.log(m.text().slice(0,200)))
const url='file://'+process.cwd()+'/K65_Palm_P7/';
await p.goto(url+'Palm.html');
for(let label of ['手托','底板','支撑','爆炸','沉孔','挂钩特写','组合']){
await p.getByText(label,{exact:true}).click({timeout:3000});console.log(await p.locator('#hint').innerText());if(label==='挂钩特写'||label==='手托')await p.screenshot({path:'.studio/p7'+label+'.png'})}
}finally{await browser.close()}})()
