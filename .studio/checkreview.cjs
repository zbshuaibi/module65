const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});
try{const p=await browser.newPage({viewport:{width:1500,height:880}});
let url='file://'+process.cwd()+'/K65_Palm_Study/';
p.on('pageerror',err=>console.log('ERROR',err.message));
await p.goto(url+'Review.html');
for(let [title,name] of [['手托','Comparison'],['组合','Together'],['俯视','Overhead']]){
 await p.getByText(title,{exact:true}).click();await p.waitForTimeout(300)
 let rect=await p.locator('section').boundingBox();
 await p.screenshot({clip:{x:0,y:0,width:1500,height:Math.round(rect.y+rect.height+18)},path:'K65_Palm_Study/'+name+'.png'})
}
await p.goto(url+'Studio.html#C');console.log(await p.locator('#caption').textContent())
for(let i of [1,0,2]){
 await p.locator('#concepts button').nth(i).click({timeout:4000});await p.waitForTimeout(350);console.log(await p.locator('#part').getAttribute('href'));await p.screenshot({path:'.studio/chk'+i+'.png'})
}
}finally{await browser.close()}})()
