const {chromium}=require(process.env.HOME+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
(async()=>{let b=await chromium.launch({channel:'chrome',headless:true,args:['--enable-unsafe-swiftshader']});try{let p=await b.newPage({viewport:{width:1100,height:535},deviceScaleFactor:2});p.on("pageerror",e=>console.log(e.message.slice(0,200)));await p.goto('file://'+process.cwd()+'/.studio/bolts.html');await p.addStyleTag({content:'header,article{display:none}canvas{height:100vh;background:transparent;filter:drop-shadow(0 15px 11px #34242b30) drop-shadow(0 3px 3px #34242b22)}body{background:radial-gradient(ellipse at 48% 38%,#fff,#e6e2df)}'});
await p.evaluate(()=>{view(3);yaw=0;pitch=Math.PI/2-8.6*Math.PI/180;zoom=5*445/1100;draw();
function label(y,t,c){document.body.insertAdjacentHTML('beforeend','<div style="position:absolute;width:100%;text-align:center;top:'+y+'px;font:bold 23px system-ui;color:'+c+'">'+t+'</div>')}
label(26,'键盘侧　·　满压间隙约 0.29 mm','#bd1534');label(470,'靠身体一侧','#345f87');
for(let i of [-1,1])for(let x of [-73,-51,51,73]){
let c=i===1?'#e11b39':'#307eb3';
document.body.insertAdjacentHTML('beforeend','<div style="position:absolute;left:'+(550+5*x-23)+'px;top:'+(267.5-115*i-23)+'px;border:4px solid '+c+';width:38px;height:38px;border-radius:100%"></div>')}});await p.waitForTimeout(350);await p.screenshot({path:'K65_P14_1/Bolt-map.png'})}finally{await b.close()}})()
