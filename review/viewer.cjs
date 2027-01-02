// Study 15 smoke test. Only run on trusted project HTML, from the repo root.
// The complete script runs with a stub DOM and renderer. No visual or WebGL validation.
const fs=require('fs'),html=fs.readFileSync('outputs/Liars-Set-Walkthrough.html','utf8'),[,lib,body]=html.split('<script>'),T={};
new Function('module','exports',lib.split('</script>')[0])({},T);
const inert=()=>{},store={};
function element(name){
 let e={clientWidth:1536,clientHeight:868,children:[],style:{},dataset:{},getBoundingClientRect:()=>({left:0,top:0,width:1536,height:868}),classList:{add:inert,contains:()=>false,remove:inert,toggle:inert},addEventListener:inert,prepend:inert,closest:()=>null,checked:['mask','props','number'].includes(name),setAttribute:inert,replaceChildren(){this.children=[]},append(...x){this.children.push(...x)},add(...x){this.append(...x)},click(){return this.onclick?.()},scrollTo:inert,getContext:()=>ctx};
 return e
}
const ctx=new Proxy({},{get:(o,p)=>()=>ctx}),d={getElementById:key=>store[key]??=element(key),body:element('body'),createElement:element,querySelectorAll:()=>[],addEventListener:inert};
T.WebGLRenderer=class {constructor(){this.domElement=element('canvas')}setSize(){} setPixelRatio(){} render(s,c){s.updateMatrixWorld(true);c.updateMatrixWorld(true)}};
const win={addEventListener:inert,matchMedia:()=>({matches:false})};
const src=body.split('</script>')[0]+String.raw`
const must=(ok,s)=>{if(!ok)throw Error(s)};
const btn=t=>{let q=$('switches').children.find(o=>o.textContent===t);if(!q)throw Error('MISSING '+t);q.click();paint()};
const camera=()=>JSON.stringify([focus.toArray(),dist,az,el,plan,walk]);
$('mask').checked=true;update();
const snap=camera();$('fixings').click();must(camera()===snap,'Camera moved');
for(const k of ['Floor screws','Wall joints','Bracing','Skin backing']){btn(k);must($('sectionName').textContent===k,k)}
must(connections.zones.length===168&&backing.length===138,'connection data');
btn('Exit connections');must(!connections.active,'connection state');
for(const k of ['W3','W7','W9','W13','W8','W10','W6']){isolate(k);paint();}
for(const k of ['show','skin','deck','access','frame']){showMode(k);paint()}
showMode('deck');btn('4 sheets');btn('Seam supports');must(qFrame.children.length===30&&qFrame.visible&&!feet.visible&&!rims.visible&&!alt.visible,'Q');btn('Plan');btn('3D');btn('5 sheets');must(!qFrame.visible&&feet.visible&&fascia.visible,'Primary frame');
for(const p of ['mantel','finishedMantel','head','shelf'])seeBoxes(p);
for(const k of ['W2','W4','W6','W10','W12','W14'])for(const p of ['both','covered','barePlan'])seePillar(k,p);
for(const k of ['M1','M2','M3','M4'])maskPlan(k)
showMode('deck');exploded=true;update();paint();
return {backing,sticks,connections:connections.zones};
`;
let res=new Function('THREE','document','window','location','devicePixelRatio','innerWidth','innerHeight','ResizeObserver','requestAnimationFrame','Option',src)(T,d,win,{protocol:'file:'},1,1536,868,class{observe(){}},inert,function(){});

for(const [name,data] of Object.entries(res)){
 const saved=JSON.parse(fs.readFileSync('work/'+name+'.json','utf8'));
 if(JSON.stringify(saved)!==JSON.stringify(data))throw Error('Walkthrough differs from work/'+name+'.json');
}
console.log('Viewer logic and embedded schedules agree. Renderer and DOM stubbed.');
