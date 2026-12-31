from pathlib import Path
s=Path("K65_Palm_P2/viewer.template").read_text().replace('P2','P3').replace('双翼挂钩手托','双钩手托').replace('双片托面 · 44 个渐变圆孔','双片托面 · 28 个后缘透孔').replace('5 种板件　/　8 件','5 种板件　/　9 件').replace('双梁铝桥','同形回钩半桥 × 2')
s=s.replace('</style>', '''#linkbtn{width:100%;background:#30363c;color:white;padding:11px;font-size:14px}#linkslide{width:100%;margin:6px 0 10px}#linkstage{font-weight:600;font-size:14px}#linkbox{border-bottom:1px solid #ddd;padding-bottom:15px;margin-bottom:18px}#linkbox p{margin:5px 0}#modes{flex-wrap:wrap}@media(max-width:460px){#modes button{padding:7px 4px;font-size:11px}#hint{font-size:10px}} </style>''')
s=s.replace('<aside><div><h2>', '''<aside><article id="linkbox"><div id="linkstage">中央双钩</div><p>两片相同的铝桥转向相反。灰、银两色分别标出两片。拖动滑块看接合过程。</p><input type="range" id="linkslide" aria-label="双钩装配" min="0" max="1000" value="1000"><button id="linkbtn">播放双钩咬合</button></article><div><h2>''')
s=s.replace('if(red==2)', 'if(red==5){outColor=vec4(vec3(.39,.43,.49)*(.55+.38*f+.17*k),1.);}\nelse if(red==2)')
s=s.replace('mat:p.material','mat:p.material===2?5:p.material').replace('if(o.mat){','if(o.mat===1){').replace('a.mat-b.mat','(a.mat===1)-(b.mat===1)')
s=s.replace('let mode=1','let link=1,joining=false;let mode=1')
s=s.replace('mode===4&&o.id===19','mode===4&&[19,26].includes(o.id)||mode===6&&[19,25,26].includes(o.id)')
s=s.replace('o.z=0;', '''if(mode===6){
       let side=28*(1-clamp(link/.36)),rise=20*(1-clamp((link-.36)/.33)),keel=-29*(1-clamp((link-.69)/.31));
       let h=o.id===25?keel:o.id===19?rise:0;
       o.off=[o.id===25?0:o.id===19?side:-side,-Math.sin(8.6*Math.PI/180)*h,Math.cos(8.6*Math.PI/180)*h];
   }
   o.z=0;''')
s=s.replace('if(mode===3){let origin','if(mode===6){let origin=[0,-142.5,14];xs=[dot(R,origin)-74,dot(R,origin)+74];ys=[dot(U,origin)-54,dot(U,origin)+54]}\n if(mode===3){let origin')
s=s.replace("8 mm 透红亚克力'][mode]","8 mm 透红亚克力','双钩咬合　/　沿板面法向嵌入，支脚从下方锁接'][mode]")
s=s.replace("$('demo').textContent=playing", """$('linkstage').textContent=mode!==6?'中央双钩':link<.36?'01　上下错开，向中央对准':link<.69?'02　银色半桥落入灰色半桥':link<.999?'03　从下方插入双榫支脚':'04　就位后用两颗 M3 锁紧';
 $('linkbtn').textContent=joining?'暂停咬合演示':'播放双钩咬合';
 $('linkslide').value=link*1000;
 $('demo').textContent=playing""")
s=s.replace('if(i===0&&mode===2)', 'if(i===0&&mode===6){yaw=.29;pitch=.76}if(i===0&&mode===2)').replace('function stop(){playing=false;', 'function stop(){joining=false;playing=false;').replace('setView(mode===3?2:mode>=4?1:0)', 'setView(mode===3?2:mode===6?0:mode>=4?1:0)').replace("'铝桥','托面']","'铝桥','托面','双钩']")
s=s.replace("$('reset').onclick=()=>select(1);", """$('reset').onclick=()=>{link=1;select(1)};
$('linkslide').oninput=e=>{let v=+e.target.value/1000;stop();if(mode!==6)select(6);link=v;update()};
$('linkbtn').onclick=()=>{
 if(joining){stop();update();return}
 stop();if(mode!==6)select(6);
 if(link>=.999)link=0;
 joining=true;let start=performance.now()-link*5450;
 function step(now){if(!joining)return;link=clamp((now-start)/5450);if(link>=1)joining=false;update();if(joining)anim=requestAnimationFrame(step)}
 anim=requestAnimationFrame(step);
};""")
Path("K65_Palm_P3/viewer.template").write_text(s)
