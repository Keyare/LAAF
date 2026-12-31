const fs=require('fs'),path=require('path'),pw=require('playwright');process.chdir(__dirname);
(async()=>{let b=await pw.chromium.launch({channel:'msedge',args:['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--no-first-run','--disable-dev-shm-usage']});try{
let p=await b.newPage({viewport:{width:1536,height:868}});p.on('pageerror',e=>console.log('ERROR',e));p.on('console',msg=>{if(msg.type()==='error'||msg.text().includes('CONTEXT'))console.log(msg.text().slice(0,200))});
await p.goto(require('url').pathToFileURL(path.resolve('../outputs/Liars-Set-Walkthrough.html')).href);await p.waitForTimeout(500);
if(!await p.evaluate(()=>document.querySelector('#studyPdf')?.getAttribute('href')==='Liars-Carpentry-Study.pdf'&&document.querySelector('#studyPdf')?.target==='_blank'&&document.querySelector('#review')?.innerText.includes('Structural review pending')))throw Error('Missing PDF link or review warning');
await p.waitForTimeout(1200);
await p.waitForFunction(()=>!renderer.getContext().isContextLost());
await p.evaluate(()=>{size();paint()});
await p.screenshot({path:'ui.jpg',quality:90});let data=await p.evaluate(()=>({sticks,walls:walls.length,objs:renderer.info.render.calls,views:Object.keys(views)}));console.log(data.walls,data.sticks.length,data.objs);fs.writeFileSync('sticks.json',JSON.stringify(data.sticks));
for(let [k,s] of [['house',"go('aud')"],['high',"go('bird')"],['framing',"showMode('frame');$('number').checked=false;go('structure')"],['platform',"showMode('deck');exploded=true;update()"],['secret',"showMode('access')"],['entrance',"showMode('skin');isolate('W7')"],['seat',"$('eyeY').value='320';$('eyeZ').value='188';seatCheck(true)"],['side',"showMode('show');go('right')"]]){
// Let the compositor present the new view, including on software-rendered runners.
await p.evaluate(s=>{document.body.classList.add('clean');size();eval(s);paint()},s);
for(let attempt=1;attempt<=10;attempt++){
 await p.waitForTimeout(attempt===1?200:900);
 const info=await p.evaluate(()=>{paint();const gl=renderer.getContext();gl.finish();return [gl.isContextLost(),W,H,renderer.info.render.calls]});
 await p.waitForTimeout(110);
 const still=await p.screenshot({path:k+'.jpg',quality:94,type:'jpeg'});
 console.log(k,still.length,info);
 if(still.length>=24000&&!info[0])break;
 if(attempt===10){console.log('EMPTY_PREVIEW_'+still.toString('base64').slice(0,60000));throw Error('Blank drawing preview '+k)}
}
}
await p.evaluate(()=>{document.body.classList.remove('clean');size();showMode('show')});
for(let sel of ['frame','skin','deck','access','show']){await p.locator('[data-mode="'+sel+'"]').click();await p.waitForTimeout(100);console.log(sel,await p.locator('#title').innerText())}
async function compareModes(){
 const camera=()=>p.evaluate(()=>{paint();return [cam.matrixWorld.toArray(),cam.projectionMatrix.toArray(),focus.toArray(),dist,orthW,plan,walk]});
 for(const shot of ['back','plan','eye']){
  await p.evaluate(shot=>{showMode('show');go(shot);if(!walk){focus.x+=11;az+=.28;el-=.09;zoom(.77)}},shot);
  const before=JSON.stringify(await camera());
  for(const sel of ['frame','skin','pillars','deck','access','show']){
   await p.locator(sel==='pillars'?'#pillars':'[data-mode="'+sel+'"]').click();
   if(JSON.stringify(await camera())!==before)throw Error('Camera moved '+shot+' / '+sel)
  }
 }
 await p.evaluate(()=>{
  go('back');paint();
  if(!walls.every(m=>m.beauty.visible&&m.frames.visible&&!m.skins.visible))throw Error('Dressed framing');
  const meshes=[];w8.g.traverseVisible(q=>{if(q.isMesh)meshes.push(q)});
  for(const sign of [1,-1]){
   const ray=new T.Raycaster(V(.625,113,US+sign*18),V(0,0,-sign),0,40);
   const first=ray.intersectObjects(meshes,false)[0]?.object;
   if(!first||(sign===1?!first.userData.finish:first.parent!==w8.frames))throw Error('W8 front/back material order')
  }
 });
 console.log('Camera kept for all tabs from orbit, plan and walking views. Dressed W8 finished face and timber rear checked.');
}
await compareModes();
await p.screenshot({path:'check-DressedBack.jpg',quality:90});
async function verifyStructure(){
 await p.locator('[data-mode="frame"]').click();
 const r=await p.evaluate(()=>{
  const list=[]; scene.traverseVisible(o=>{if(o.userData.part)list.push(o)});
  const ribs=list.filter(o=>deckData.members.some(m=>m.id===o.userData.part&&m.material==='2x4'));
  const kind=name=>list.filter(q=>q.userData.kind===name),role=name=>list.filter(q=>q.userData.role===name);
  if(deckData.option!=='B'||kind('diagonal').length!==2||kind('joint').length!==1||kind('chord').length||role('edge').length!==13||role('post').length!==4||role('interior').length!==19)throw Error('Option B geometry');
  const count=k=>{let n=0;scene.traverseVisible(q=>{if(q.userData[k])n++});return n};
  if(count('splice')!==14||count('wedge')!==16)throw Error('Rail plates or triangular blocks missing');
  let web=new T.Box3().setFromObject(kind('joint')[0]);
  if(Math.abs(web.min.x+.375)>.001||Math.abs(web.max.x-.375)>.001||Math.abs(web.min.y)>.001||Math.abs(web.max.y-8.25)>.001||Math.abs(web.min.z-US-96.75)>.001)throw Error('Centre joint position');
  if(![...role('post'),...role('edge'),...role('interior')].every(q=>{const box=new T.Box3().setFromObject(q);return Math.abs(box.min.y)<.001&&Math.abs(box.max.y-8.25)<.001}))throw Error('Post height');
  return [list.length, ribs.length, ribs.every(o=>{
    let box=new T.Box3().setFromObject(o);
    return Math.abs(box.min.y-4.75)<.001 && Math.abs(box.max.y-8.25)<.001;
  }), !shell.visible&&!mod.visible&&!alt.visible&&!fascia.visible && built.visible]
 });
 if(JSON.stringify(r)!==JSON.stringify([67,10,true,true]))throw Error('Frame view failed '+r);
 console.log('Frames: 20 plywood plus upright joint, 10 flush 2x4, 13 edge + 4 posts + 19 J');
}
await verifyStructure();
// Test the actual world-space footprints, including both mirrored skin layers.
// The triangles touch the square ends. No frame may enter another face.
await p.evaluate(()=>{
 scene.updateMatrixWorld(true);
 const hull=(m,x,z,w,d)=>[[x,z],[x+w,z],[x+w,z-d],[x,z-d]].map(([u,v])=>{
   const a=m.g.localToWorld(V(u,0,v));return [a.x,a.z]
 });
 const separated=(a,b)=>[a,b].some(p=>p.some(([x,z],i)=>{
  const [u,v]=p[(i+1)%p.length],onto=poly=>poly.map(([r,s])=>(v-z)*r-(u-x)*s);
  const l=onto(a),r=onto(b);
  return Math.max(...l)<=Math.min(...r)+1e-5||Math.max(...r)<=Math.min(...l)+1e-5
 }));
 for(const key of ['W2','W4','W6','W10','W12','W14']){
  const m=wallBy(key),parts=[];
  for(const root of [m.skins,m.frames])root.traverse(o=>{
   if(!o.isMesh)return;
   if(o.userData.wedge){
    const pts=[],a=o.geometry.attributes.position;
    for(let i=0;i<a.count;i++){
     let q=new T.Vector3().fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld);
     if(!pts.some(([x,z])=>Math.hypot(q.x-x,q.z-z)<1e-5))pts.push([q.x,q.z]);
    }
    if(pts.length!==3)throw Error('Block shape');
    parts.push({poly:pts,wood:true});return
   }
   const b=new T.Box3().setFromObject(o),x=b.min.x,z=b.min.z,u=b.max.x,v=b.max.z;
   parts.push({poly:[[x,z],[u,z],[u,v],[x,v]],wood:root===m.frames});
  });
  const adjacent={W2:[1,3],W4:[3,5],W6:[5,7],W10:[9,11],W12:[11,13],W14:[13,15]};
  for(const id of adjacent[key]){
   const f=wallBy('W'+id),footprint=hull(f,0,0,f.w,3.625);
   if(parts.some(q=>!separated(q.poly,footprint)))throw Error(key+' crosses W'+id);
  }
  for(const s of parts.filter(q=>!q.wood))for(const t of parts.filter(q=>q.wood))
   if(!separated(s.poly,t.poly))throw Error('Frame through skin '+key);
 }
});
console.log('All six pillars clear their skins and neighbouring flats');
const visibleBackings=()=>p.evaluate(()=>{let groups={};scene.traverseVisible(q=>{const k=q.userData.back;if(k)groups[k]=(groups[k]||0)+1});return groups});
await p.locator('#switches').getByText('W8 alcoves',{exact:true}).click();
const boxCount=()=>p.evaluate(()=>{let keys=new Set();scene.traverseVisible(q=>{if(q.userData.recess)keys.add(q.userData.recess)});return keys.size});
const pickDetail=async label=>p.locator('#partTools').getByText(label,{exact:true}).click({timeout:4000});
async function checkSightlines(access=false){
 const misses=await p.evaluate(access=>{
  const root=access?accessWall:w8.g,parts=[],failed=[];
  scene.updateMatrixWorld(true);
  root.traverseVisible(o=>{if(o.isMesh)parts.push(o)});
  const first=(x,y,dx=0)=>{
   const r=new T.Raycaster(V(x-126,y,US+1),V(dx,0,-1).normalize(),0,20);
   return r.intersectObjects(parts,false)[0]?.object.userData.recess||'-'
  };
  for(const [x,id,left,right] of [[56.5,'N1B','N1L','N1R'],[196.75,'N2B','N2L','N2R'],[94,'FB1'],[126.625,'FH'],[159,'FB2']]){
   for(const y of [40,48,55,72,80])if(first(x,y)!==id)failed.push([x,y,id,first(x,y)]);
   if(left)for(const [dx,expect] of [[-.6,left],[.6,right]])if(first(x,52,dx)!==expect)failed.push([x,dx,expect,first(x,52,dx)]);
  }
  if(first(126.625,18)!=='-')failed.push('rear access blocked');
  return failed;
 },access);
 if(misses.length)throw Error('W8 audience sightlines '+JSON.stringify(misses));
}
if(await boxCount()!==76)throw Error('W8 assembled count');
await checkSightlines();await p.screenshot({path:'check-W8-Front.jpg',quality:92});
await pickDetail('Backstage');await p.screenshot({path:'check-W8-Rear.jpg',quality:92});
await pickDetail('Bare frames');
if(await boxCount()!==63)throw Error('W8 box frame count');
await p.screenshot({path:'check-W8.jpg',quality:92});
await pickDetail('Look down');
await p.screenshot({path:'check-W8-Top.jpg',quality:92});
await pickDetail('Skins only');
if(await boxCount()!==13)throw Error('W8 box skin count');
const seen=prop=>p.evaluate(k=>{let a=[];scene.traverseVisible(q=>{if(q.userData[k])a.push(q.userData[k])});return a},prop);
await pickDetail('Rear corner');
if((await seen('frameKind')).filter(x=>x==='corner').length!==6)throw Error('Shared corners');
await p.screenshot({path:'check-Corner9.jpg',quality:92});
await pickDetail('Door head');
if(!(await seen('recess')).includes('H01'))throw Error('Door head');
await p.screenshot({path:'check-Door9.jpg',quality:92});
await pickDetail('W8 joints');
if((await seen('splice')).length!==6||(await seen('topRail')).length!==3)throw Error('W8 splice count');
await p.screenshot({path:'check-Rails9.jpg',quality:92});
await pickDetail('Left joint');await p.screenshot({path:'check-Joint9.jpg',quality:92});
await pickDetail('Remove plates');
if((await seen('splice')).length)throw Error('Splices left');
await pickDetail('Fit plates');await pickDetail('Whole rear');
await pickDetail('Pot shelf');
if(await boxCount()!==3||(await seen('sillFront')).length!==1)throw Error('Shelf');
await p.screenshot({path:'check-Shelf9.jpg',quality:92});
await p.locator('[data-mode="access"]').click();
await checkSightlines(true);
await p.locator('#switches').getByText('From stage',{exact:true}).click();
await p.screenshot({path:'check-Access.jpg',quality:92});
await p.locator('#pillars').click();
for (const key of ['W2','W4','W6','W10','W12','W14']){
 await pickDetail(key);
 const ok=await p.evaluate(key=>{
  const visible=[],packs=[],depths={};
  scene.traverseVisible(q=>{if(q.userData.pillarFace){visible.push(q.userData.pillarFace);depths[q.userData.pillarFace]=q.scale.z;}if(q.userData.packing)packs.push(q)});
  return choice.key===key&&visible.includes(key+'F')&&visible.includes(key+'S')&&visible.length===sticks.filter(s=>s[0]===key+'F'||s[0]===key+'S').length&&packs.length===0&&depths[key+'F']===(choice.step?2:1.5)&&depths[key+'S']===1.5;
 },key);
 if(!ok)throw Error('Pillar framing '+key);
}
for(const key of ['W10','W12','W6','W4']){
 await pickDetail(key);
 for(const view of ['Wall joint','Lift blocks','Joint 3D']){
  await pickDetail(view);
  if((await seen('wedge')).length!==(view==='Lift blocks'?0:4))throw Error('Blocks '+key);
  if(key==='W10'||key==='W12')await p.screenshot({path:'check-'+key+view.split(' ')[0]+'.jpg',quality:92});
 }
}
for(const key of ['W2','W4']){
 await pickDetail(key);
 for(const label of ['Corner','96″ joint','Above','Separate','Skinned','Reverse','Full height']){
  await pickDetail(label);
  await p.screenshot({path:'check-'+key+'-'+label.replace(/[^a-z]/ig,'')+'.jpg',quality:90});
 }
}
console.log('All six pillar pairs and W8 audience sightlines verified.');
await verifyStructure();
const backsSeen=await visibleBackings();
for(const [k,n] of Object.entries({former:12,tie:18}))if(backsSeen[k]!==n)throw Error('Backings '+JSON.stringify(backsSeen));
const toggle=name=>p.locator('#switches').getByText(name,{exact:true}).click({timeout:3000});
await toggle('Wrap detail');
for(let [i,name] of ['1 Frame','2 Deck','3 Edge legs','4 Wrap skin'].entries()){
 await toggle(name);
 const r=await p.evaluate(()=>{
   const shown=[]; scene.traverseVisible(q=>{if(q.userData.role==='edge')shown.push(q)});
   return [rims.visible,mod.visible,shown.length,fascia.visible,shown.every(q=>{
     const bounds=new T.Box3().setFromObject(q);
     return q.userData.role==='edge'&&Math.abs(bounds.min.y)<.001&&Math.abs(bounds.max.y-8.25)<.001;
   })]
 });
 if(JSON.stringify(r)!==JSON.stringify([true,i>0,i>1?13:0,i===3,true]))throw Error('Wrap step '+name+' '+r);
 await p.screenshot({path:'check-Stage'+i+'.jpg',quality:90});
}
await toggle('Joint close-up');await toggle('See through');
if(!await p.evaluate(()=>wrapClose&&showThrough&&fascia.visible&&fascia.children.length===6&&fascia.children.map(m=>m.userData.grain).join()==='long,short,long,long,short,long'&&fascia.children.every(m=>m.material.transparent)))throw Error('Fascia');
await p.screenshot({path:'check-Joint.jpg',quality:92});
await toggle('3 Edge legs');await p.screenshot({path:'check-Upright.jpg',quality:92});
console.log('Wrap detail, upright heights and joint close-up verified');
await p.locator('[data-mode="skin"]').click();
if((await visibleBackings()).liner!==6)throw Error('Opening liners');
await verifyStructure();

await p.evaluate(()=>go('structure'));await p.screenshot({path:'check-Frames.jpg',quality:92});
await p.locator('#switches').getByText('Platform frame',{exact:true}).click();
if(!await p.evaluate(()=>mode==='deck'&&layer==='frame'&&rims.visible&&feet.visible&&!mod.visible))throw Error('Frame closeup');
await p.screenshot({path:'check-Close.jpg',quality:92});
await toggle('Centre joint');
if(!await p.evaluate(()=>layer==='frame'&&rims.visible&&feet.visible&&!mod.visible&&ghostLines.visible&&!plan&&Math.abs(focus.x)<.001&&Math.abs(focus.z-US-104)<.001))throw Error('Nose support detail');
await p.screenshot({path:'check-Centre.jpg',quality:92});
await p.locator('#switches').getByText('4 sheets',{exact:true}).click();
await verifyStructure();
await p.locator('[data-mode="deck"]').click();
await p.locator('#switches').getByText('5 sheets',{exact:true}).click();
await p.locator('[data-mode="deck"]').click();
for(const k of ['Framing','Plan','Legs','3D','4 sheets','5 sheets']){
 await p.locator('#switches').getByText(k,{exact:true}).click({timeout:3000});
 let [n,l,f,top,alt,plan]=await p.evaluate(()=>[rims.children.length,feet.children.length,layer,mod.visible,altTop,window.document.querySelector('#switches').textContent]);
 if(n!==31||l!==36||(k==='Legs'&&f!=='feet')||(k==='Framing'&&f!=='frame')||(k==='5 sheets'&&!top)||(k==='4 sheets'&&!alt))throw Error('Platform view failed '+k);
 if(k==='Legs'||k==='Plan')await p.screenshot({path:'check-'+k+'.jpg',quality:90});
}
await p.locator('[data-mode="show"]').click();
await p.locator('#layoutBtn').click();
for(let j=0;j<4;j++){
 await p.locator('#geoTabs button').nth(j).click({timeout:2500});
 if(!await p.locator('#geoPage svg').isVisible()||await p.locator('#geoPage text').count()<15)throw Error('Layout figure '+j);
}
await p.locator('#geoPlus').click();await p.locator('#geoMinus').click();await p.locator('#geoClose').click();
await p.evaluate(()=>{showMode('frame');isolate('W5')});
if(!((await p.locator('#description').innerText()).includes('-30°')))throw Error('Missing W5 angle');
await p.evaluate(()=>{showMode('show');go('aud')});
console.log('Layout G01-G04 and W5 angle verified');
await p.locator('#walk').click();await p.keyboard.down('w');await p.waitForTimeout(300);await p.keyboard.up('w');console.log('walk',await p.evaluate(()=>[walk,focus.z]));await p.locator('#tour').click();await p.waitForTimeout(500);console.log('tour',await p.evaluate(()=>tour));await p.locator('#tour').click();await p.setViewportSize({width:412,height:815});await p.locator('#close').click();await p.locator('#home').click();await p.screenshot({path:'mobile.jpg',quality:90});await compareModes()
}finally{await b.close()}})()
