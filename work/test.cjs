const fs=require('fs'),path=require('path'),pw=require('playwright');process.chdir(__dirname);
(async()=>{let b=await pw.chromium.launch({...(process.env.LAAF_BROWSER?{executablePath:process.env.LAAF_BROWSER}:{channel:'msedge'}),args:['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader','--no-first-run','--disable-dev-shm-usage']});try{
let p=await b.newPage({viewport:{width:1536,height:868}});p.on('pageerror',e=>console.log('ERROR',e));p.on('console',msg=>{if(msg.type()==='error'||msg.text().includes('CONTEXT'))console.log(msg.text().slice(0,200))});
await p.goto(require('url').pathToFileURL(path.resolve('../outputs/Liars-Set-Walkthrough.html')).href);await p.waitForTimeout(500);
if(!await p.evaluate(()=>document.querySelector('#studyPdf')?.getAttribute('href')==='Liars-Carpentry-Study.pdf'&&document.querySelector('#studyPdf')?.target==='_blank'&&document.querySelector('#review')?.innerText.includes('Structural review pending')))throw Error('Missing PDF link or review warning');
await p.waitForTimeout(1200);
await p.waitForFunction(()=>!renderer.getContext().isContextLost());
await p.evaluate(()=>{size();paint()});
await p.screenshot({path:'ui.jpg',quality:90});let data=await p.evaluate(()=>({sticks,backing,zones:connections.zones,walls:walls.length,objs:renderer.info.render.calls,views:Object.keys(views)}));console.log(data.walls,data.sticks.length,data.objs);fs.writeFileSync('sticks.json',JSON.stringify(data.sticks));
fs.writeFileSync('backing.json',JSON.stringify(data.backing,null,2)+'\n');
fs.writeFileSync('connections.json',JSON.stringify(data.zones,null,2)+'\n');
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
   const ray=new T.Raycaster(V(-23.375,113,US+sign*18),V(0,0,-sign),0,40);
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
  if(deckData.option!=='B'||kind('diagonal').length!==2||kind('joint').length!==2||kind('chord').length||role('edge').length!==13||role('post').length!==4||role('interior').length!==19)throw Error('Option B geometry');
  const count=k=>{let n=0;scene.traverseVisible(q=>{if(q.userData[k])n++});return n};
  if(count('contact')!==0||count('surround')!==54||count('splice')||count('wedge')!==16)throw Error('Unexpected splice or missing triangular blocks');
  for(const [i,obj] of kind('joint').entries()){let web=new T.Box3().setFromObject(obj);
  if(Math.abs(web.min.x+.75-i*.75)>.001||Math.abs(web.max.x-i*.75)>.001||Math.abs(web.min.y)>.001||Math.abs(web.max.y-8.25)>.001||Math.abs(web.min.z-US-96.75)>.001)throw Error('Centre joint position');}
  if(![...role('post'),...role('edge'),...role('interior')].every(q=>{const box=new T.Box3().setFromObject(q);return Math.abs(box.min.y)<.001&&Math.abs(box.max.y-8.25)<.001}))throw Error('Post height');
  return [list.length, ribs.length, ribs.every(o=>{
    let box=new T.Box3().setFromObject(o);
    return Math.abs(box.min.y-4.75)<.001 && Math.abs(box.max.y-8.25)<.001;
  }), !shell.visible&&!mod.visible&&!alt.visible&&!fascia.visible && built.visible]
 });
 if(JSON.stringify(r)!==JSON.stringify([68,10,true,true]))throw Error('Frame view failed '+r);
 console.log('Frames: 20 plywood plus paired webs, 10 flush 2x4, 13 edge + 4 posts + 19 J');
}
await verifyStructure();
// A single touching rail is not enough. Test front and return separately
// at the actual timber planes, including the handed entrance and bevel cuts.
await p.evaluate(()=>{
 scene.updateMatrixWorld(true);
 const assert=(ok,s)=>{if(!ok)throw Error('Bare joint '+s)};
 const close=(a,b)=>Math.abs(a-b)<.0001;
 const members=m=>{
  const out=[];
  m.frames.traverse(o=>{
   if(o.isMesh&&o.userData.stickIndex!=null)out.push({o,b:new T.Box3().setFromObject(o)});
  });
  return out
 };
 const meets=(a,b)=>{
  const v=['x','y','z'].map(k=>Math.min(a.max[k],b.max[k])-Math.max(a.min[k],b.min[k])).sort((a,b)=>a-b);
  return close(v[0],0)&&v[1]>.01
 };
 // Coordinates of real vertices in the adjacent flat's frame.
 const relative=(o,m)=>{
  const a=o.geometry.attributes.position;
  return Array.from({length:a.count},(_,i)=>m.g.worldToLocal(o.localToWorld(V().fromBufferAttribute(a,i))))
 };
 for(const id of [2,4,6,10,12,14]){
  const m=wallBy('W'+id),timber=members(m);
  const at=(face,h,n)=>{
   const target=members(wallBy(typeof n==='string'?n:'W'+n));
   const hit=timber.some(({o,b})=>o.userData.pillarFace===m.key+face&&b.min.y<=h&&b.max.y>=h&&target.some(t=>t.b.min.y<=h&&t.b.max.y>=h&&meets(b,t.b)));
   assert(hit,m.key+face+' / '+n+' at '+h)
  };
  if(!m.turn){
   for(const h of [.375,96,131.625]){
    at('F',h,id===2?1:15);at('S',h,id===2?3:13)
   }
   continue
  }
  const flat=wallBy(id<8?'W5':'W11');
  // Square flat ends meet the hypotenuse of every block. Each
  // opposite leg bears against a post, not just the finished skin.
  const end=[4,10].includes(id)?0:flat.w;
  const row=(a,h)=>a.min.y<=h&&a.max.y>=h;
  assert(m.cornerBlocks.length===4,m.key+' block rows');
  for(const block of m.cornerBlocks){
   const v=relative(block,flat).filter(q=>close(q.x,end)),h=block.userData.y;
   assert(v.some(q=>close(q.z,0))&&v.some(q=>close(q.z,-3.625)),m.key+' block to flat '+h);
   const box=new T.Box3().setFromObject(block);
   assert(timber.some(t=>t.o.userData.kind==='stile'&&row(t.b,h)&&meets(t.b,box)),m.key+' block to post '+h);
  }
  if(m.step){
   at('S',.375,id===4?'M1':'M4');
   for(const h of [96.375,131.625])at('S',h,id===4?3:13);
   const bevel=relative(timber.find(t=>t.o.userData.profile).o,flat).filter(q=>close(q.z,-.125));
   const trim=trimRange(flat.id,flat.w)[id===4?0:1];
   assert(bevel.length&&bevel.some(q=>close(q.x,trim)),m.key+' scribe against bare outer bay');
   assert(close(Math.max(...bevel.map(q=>q.x))-Math.min(...bevel.map(q=>q.x)),.75/Math.cos(Math.PI/6)),m.key+' bevel bearing');
   assert(close(Math.abs(trim-end),2.276352413),m.key+' skin cutback');
  }else{
   const n=id===6?7:9,entrance=wallBy('W'+n);
   for(const h of [.375,96,152.625]){at('F',h,n);at('S',h,n)}
   for(const h of [24,48,72,120,144])at('S',h,n);
   for(const {o} of timber.filter(t=>t.o.userData.pillarFace===m.key+'S')){
    const local=relative(o,entrance);
    assert(close(o.scale.z,2.25)&&close(Math.min(...local.map(q=>q.z)),-.125),m.key+' return flush to frame')
   }
   const [left,right]=trimRange(n,entrance.w);
   assert(close(right-left,67.9375)&&close(id===6?left:entrance.w-right,4.375),m.key+' skin stops at return');
  }
 }
});
console.log('Bare front and return contact, masked steps, two bevelled posts and 16 block seats checked.');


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
   if(o.userData.wedge||o.userData.profile||o.userData.closureSkin){
    const pts=[],a=o.geometry.attributes.position;
    for(let i=0;i<a.count;i++){
     let q=new T.Vector3().fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld);
     if(!pts.some(([x,z])=>Math.hypot(q.x-x,q.z-z)<1e-5))pts.push([q.x,q.z]);
    }
    if(pts.length!==(o.userData.wedge?3:4))throw Error('Section shape');
    const mid=pts.reduce((m,[x,z])=>[m[0]+x/pts.length,m[1]+z/pts.length],[0,0]);
    pts.sort(([x,z],[u,v])=>Math.atan2(z-mid[1],x-mid[0])-Math.atan2(v-mid[1],u-mid[0]));
    parts.push({poly:pts,wood:root===m.frames});return
   }
   const b=new T.Box3().setFromObject(o),x=b.min.x,z=b.min.z,u=b.max.x,v=b.max.z;
   parts.push({poly:[[x,z],[u,z],[u,v],[x,v]],wood:root===m.frames});
  });
  const adjacent={W2:[1,3],W4:[3,5],W6:[5,7],W10:[9,11],W12:[11,13],W14:[13,15]};
  for(const id of adjacent[key]){
   const f=wallBy('W'+id),footprint=hull(f,0,-.125,f.w,3.5);
   const [l,r]=trimRange(id,f.w),skin=hull(f,l,0,r-l,.125);
   if(parts.some(q=>!separated(q.poly,footprint)||!separated(q.poly,skin)))throw Error(key+' crosses W'+id);
  }
  for(const s of parts.filter(q=>!q.wood))for(const t of parts.filter(q=>q.wood))
   if(!separated(s.poly,t.poly))throw Error('Frame through skin '+key);
 }
});
console.log('All six pillars clear their skins and neighbouring flats');
await p.evaluate(()=>{
 // Only boxes have axis-aligned faces here. The 30° joints are checked separately.
 const boxes=m=>{
  const arr=[];m.frames.traverse(o=>{
   if(o.isMesh&&(o.userData.contact||o.userData.stickIndex!=null))arr.push({id:o.userData.contact,b:new T.Box3().setFromObject(o)})
  });return arr
 };
 const meets=(a,b)=>{
  const d=['x','y','z'].map(k=>Math.min(a.b.max[k],b.b.max[k])-Math.max(a.b.min[k],b.b.min[k])).sort((x,y)=>x-y);
  return Math.abs(d[0])<.0001&&d[1]>.01
 };
 for(const [id,sids] of [[2,[1,3]],[4,[3]],[6,[7]],[10,[9]],[12,[13]],[14,[13,15]]]){
  const pl=boxes(wallBy('W'+id));
  for(const other of sids){
   const f=boxes(wallBy('W'+other));
   if(!pl.some(a=>f.some(b=>meets(a,b))))throw Error('Gap W'+id+' to W'+other);
  }
  for(const q of pl.filter(a=>a.id))if(!pl.some(a=>!a.id&&meets(a,q)))throw Error('Floating '+q.id);
 }
 for(const id of [2,4,6,10,12,14]){
   const m=wallBy('W'+id),nodes=[];
   m.frames.traverse(o=>{if(o.isMesh&&o.userData.pillarFace)nodes.push(o)});
   const corners=nodes.filter(o=>o.userData.shared),seams=nodes.filter(o=>o.userData.kind==='seam');
   const box=o=>({b:new T.Box3().setFromObject(o)});
   if(corners.length!==(m.h===153?2:1)||seams.length!==2||nodes.some(o=>o.userData.kind==='toggle'))throw Error('Shared posts '+id);
   for(const s of seams){
    const b=box(s).b;
    if(Math.abs(b.min.y-95.25)>.001||Math.abs(b.max.y-96.75)>.001||!corners.some(c=>meets(box(c),box(s))))throw Error('Unbacked seam '+id);
   }
   for(let j=0;j<nodes.length;j++)for(const q of nodes.slice(0,j)){
    const a=box(nodes[j]).b,b=box(q).b;
    if(['x','y','z'].every(d=>Math.min(a.max[d],b.max[d])-Math.max(a.min[d],b.min[d])>.0001))throw Error('Pillar timber overlap '+id);
   }
  }
 const back=boxes(w8);
 for(const id of [7,9]){
  const end=boxes(wallBy('W'+id));
  if(!end.some(a=>back.some(b=>meets(a,b))))throw Error('Rear corner '+id)
 }
 for(const [k,keys] of Object.entries({M1:['W3','W4'],M2:['W7'],M3:['W9'],M4:['W12','W13']})){
  const mask=boxes(wallBy(k));
  for(const key of keys){
   const timber=boxes(wallBy(key));
   if(!mask.some(a=>timber.some(b=>meets(a,b))))throw Error(k+' unsupported at '+key)
  }
 }
});
console.log('Timber contact at straight walls and both W8 corners verified');
const visibleBackings=()=>p.evaluate(()=>{let groups={};scene.traverseVisible(q=>{const k=q.userData.back;if(k)groups[k]=(groups[k]||0)+1});return groups});
await p.locator('#switches').getByText('Mask joints',{exact:true}).click();
for(const key of ['M1','M2','M3','M4']){
 await p.locator('#switches').getByText(key,{exact:true}).click();
 if(!await p.evaluate(k=>maskJoint===k&&plan&&maskPaths[k].every(j=>wallBy(j).g.visible),key))throw Error('Mask view '+key);
 if(key==='M1'||key==='M2')await p.screenshot({path:'check-Plan-'+key+'.jpg',quality:92});
}
await p.evaluate(()=>showMode('frame'));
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
await pickDetail('Surround');
if((await seen('surround')).length!==54)throw Error('Surround frame missing');
await p.screenshot({path:'check-mantel.jpg',quality:92});
await pickDetail('Finished surround');
if((await seen('surround')).length!==78)throw Error('Surround skin missing');
await p.screenshot({path:'check-mantel-skin.jpg',quality:92});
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
  return choice.key===key&&visible.includes(key+'F')&&visible.includes(key+'S')&&visible.length===sticks.filter(s=>s[0]===key+'F'||s[0]===key+'S').length&&packs.length===0&&depths[key+'F']===(choice.step?2:choice.turn?3.5:1.5)&&depths[key+'S']===(choice.turn&&!choice.step?2.25:1.5);
 },key);
 if(!ok)throw Error('Pillar framing '+key);
 if(!await p.evaluate(()=>adjacentWalls[choice.id].every(id=>wallBy('W'+id).g.visible&&wallBy('W'+id).frames.visible&&!wallBy('W'+id).skins.visible)))throw Error('Wall assembly '+key);
 if(['W10','W2','W4'].includes(key))await p.screenshot({path:'check-'+key+'-both.jpg',quality:92});
 await pickDetail('Bare plan');
 if(!await p.evaluate(()=>plan&&cam.isOrthographicCamera&&adjacentWalls[choice.id].every(id=>wallBy('W'+id).g.visible&&!wallBy('W'+id).skins.visible)&&!choice.skins.visible))throw Error('Bare plan '+key);
 await p.screenshot({path:'check-'+key+'-plan.jpg',quality:92});
 await pickDetail('Fit skins');
 if(!await p.evaluate(()=>adjacentWalls[choice.id].every(id=>wallBy('W'+id).skins.visible)))throw Error('Covered neighbors');
 await pickDetail('Both walls');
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
const toggle=name=>p.locator('#switches').getByText(name,{exact:true}).click({timeout:20000});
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
async function checkFourSheetSwap(){
 const switchTo=async label=>p.locator('#switches').getByText(label,{exact:true}).click({timeout:20000});
 await switchTo('4 sheets');
 await switchTo('Plan');
 const result=await p.evaluate(()=>{
  paint(); scene.updateMatrixWorld(true);
  if(!plan||!altTop||!alt.visible||mod.visible||feet.visible||rims.visible)throw Error('Alternate deck and framing mixed');
  const panels=Object.fromEntries(alt.children.map(g=>[g.userData.id,g.children[0]]));
  if(Object.keys(panels).length!==8)throw Error('Panel count');
  const footprint=mesh=>{
   const a=mesh.geometry.attributes.position, pts=[];
   for(let i=0;i<a.count;i++){
    const point=new T.Vector3().fromBufferAttribute(a,i).applyMatrix4(mesh.matrixWorld);
    const x=point.x,d=point.z-US;
    if(!pts.some(p=>Math.abs(p[0]-x)<.0001&&Math.abs(p[1]-d)<.0001))pts.push([x,d])
   }
   return pts
  };
  const c=footprint(panels.C1),d=footprint(panels.D3);
  for(const x of [-24,24])for(const y of [0,96])
    if(!c.some(t=>Math.abs(t[0]-x)<.0001&&Math.abs(t[1]-y)<.0001))throw Error('C1 missing corner');
  if(c.length!==4||Math.abs(Math.min(...d.map(t=>t[1]))-96)>.0001||Math.abs(Math.max(...d.map(t=>t[1]))-114.34275)>.0001)throw Error('C1 or D3 clipped incorrectly');
  for(const id of ['D4','D3','D5'])if(Math.abs(Math.min(...footprint(panels[id]).map(t=>t[1]))-96)>.0001)throw Error(id+' seam');
  return [c,d.length]
 });
 console.log('Whole 4 × 8 C1, curved D3, continuous 96″ seam',result);
 await p.screenshot({path:'check-four-plan.jpg',quality:94});
 for(const [id,x,d,re] of [['C1',-6,33,/48″ × 96″/],['D3',-6,108,/48″ × 18 1\/2″/],['D4',-32,104,/47 7\/8″ × 23 3\/4″/],['D5',32,104,/47 7\/8″ × 23 3\/4″/]]){
  const coords=await p.evaluate(([x,d])=>{
   const rect=can.getBoundingClientRect(),v=V(x,rise,US+d).project(cam);
   return [rect.left+(v.x+1)*rect.width/2,rect.top+(1-v.y)*rect.height/2]
  },[x,d]);
  await p.mouse.move(...coords);await p.keyboard.down('i');
  await p.waitForFunction(()=>$('inspectCard').hidden===false,null,{timeout:8000});
  const txt=await p.locator('#inspectCard').innerText();
  console.log(txt.split('\n').join(' '));
  if(!txt.includes(id)||!re.test(txt)||(id==='C1'&&/radius/i.test(txt))||(id==='D3'&&!/Nose radius/i.test(txt)))throw Error('Alternate inspection '+txt);
  await p.keyboard.up('i')
 }
 const previousWrap=await p.evaluate(()=>skinOn);
 await switchTo('Seam supports');
 if(!await p.evaluate(()=>qFrame.visible&&qFrame.children.length===30&&!feet.visible&&!rims.visible&&!alt.visible&&!fascia.visible))throw Error('Q isolation');
 await switchTo('Seam supports');
 await switchTo('3D');
 await switchTo('Explode');
 await p.screenshot({path:'check-four-explode.jpg',quality:93});
 await switchTo('5 sheets');
 if(!await p.evaluate(()=>!altTop&&!exploded&&!plan&&!alt.visible&&mod.visible&&feet.visible&&rims.visible))throw Error('Did not restore Option B');
 if(await p.evaluate(()=>fascia.visible)!==previousWrap)throw Error('Fascia preference changed')
}
await checkFourSheetSwap();
await p.locator('#switches').getByText('4 sheets',{exact:true}).click();
await verifyStructure();
await p.locator('[data-mode="deck"]').click();
await p.locator('#switches').getByText('5 sheets',{exact:true}).click();
await p.locator('[data-mode="deck"]').click();
for(const k of ['Framing','Plan','Legs','3D','4 sheets','5 sheets']){
 await p.locator('#switches').getByText(k,{exact:true}).click({timeout:20000});
 let [n,l,f,top,alt,plan]=await p.evaluate(()=>[rims.children.length,feet.children.length,layer,mod.visible,altTop,window.document.querySelector('#switches').textContent]);
 if(n!==32||l!==36||(k==='Legs'&&f!=='feet')||(k==='Framing'&&f!=='frame')||(k==='5 sheets'&&!top)||(k==='4 sheets'&&!alt))throw Error('Platform view failed '+k);
 if(k==='Legs'||k==='Plan')await p.screenshot({path:'check-'+k+'.jpg',quality:90});
}
await p.locator('[data-mode="show"]').click();
await p.locator('#layoutBtn').click();
for(let j=0;j<4;j++){
 await p.locator('#geoTabs button').nth(j).click({timeout:20000});
 if(!await p.locator('#geoPage svg').isVisible()||await p.locator('#geoPage text').count()<15)throw Error('Layout figure '+j);
}
await p.locator('#geoPlus').click();await p.locator('#geoMinus').click();await p.locator('#geoClose').click();
await p.evaluate(()=>{showMode('frame');isolate('W5')});
if(!((await p.locator('#description').innerText()).includes('-30°')))throw Error('Missing W5 angle');
await p.evaluate(()=>{showMode('show');go('aud')});
console.log('Layout G01-G04 and W5 angle verified');
async function checkInspector(){
 const cards=async(k,expected)=>{
  const coords=await p.evaluate(k=>{
   if(k===0||k===1){showMode(k?'skin':'frame');isolate('W3')}
   if(k===2)seeBoxes('head');
   if(k===3){go('deck');layer='frame';plan=true;fit();update()}
   if(k===4)seeBoxes('mantel');
   if(k===5){go('aud');showMode('show');isolate('W8')}
   if(k===6){go('deck');layer='top';plan=true;fit();update()}
   paint();
   const r=can.getBoundingClientRect();
   const v=[wallBy('W3').g.localToWorld(V(26,131.625,-.125)),wallBy('W3').g.localToWorld(V(27,111,0)),V(.625,37.75,US-13.75),V(-24,8.25,US+24),V(69.75-126,47,US+3.375),V(0,136,US),V(-12,9,US+34)][k].project(cam);
   return [r.left+(v.x+1)*r.width/2,r.top+(1-v.y)*r.height/2,JSON.stringify([focus,dist,az,el,walk,plan,mode])]
  },k);
  await p.mouse.move(coords[0],coords[1]);await p.keyboard.down('i');
  await p.waitForFunction(()=>!$('inspectCard').hidden,null,{timeout:6000});
  let label=await p.locator('#inspectCard').innerText();
  console.log(k,label.split('\n').slice(0,2).join(' '));
  if(!expected.test(label)||/NaN|undefined/.test(label))throw Error('Wrong inspected part '+label);
  if(k===0||k===3||k===4)await p.screenshot({path:'check-Inspect'+k+'.jpg',quality:92});
  if(k===3){await p.mouse.wheel(0,80);await p.keyboard.press('Escape')}
  await p.keyboard.up('i');
  if(!await p.evaluate(before=>$('inspectCard').hidden&&!inspect.active&&before===JSON.stringify([focus,dist,az,el,walk,plan,mode]),coords[2]))throw Error('Inspector changed camera or failed to close')
 };
 for(const [i,test] of [/50 1\/4″/,/W3B/i,/H01/,/M1-05/,/SR0/i,/W8E/i,/M1/].entries())await cards(i,test);
 await p.evaluate(()=>{go('aud');showMode('show')})
}
await checkInspector();
async function checkStandardMarks(){
 const camera=()=>p.evaluate(()=>JSON.stringify([focus,dist,az,el,walk,plan,mode,orthW]));
 const check=async (count,faces)=>p.evaluate(([count,faces])=>{
  const active=$('markStandards').getAttribute('aria-pressed')==='true';
  if(active!==(count>0)||$('standardStatus').hidden===active||active&&!$('standardStatus').textContent.includes(count+' of 10'))throw Error('Standard count');
  let overlays=0,stockCount=0;
  for(const m of walls){
   m.g.traverseVisible(o=>{if(o.isMesh&&o.userData.ghost&&o.material.color.getHex()===0xff51ab)overlays++});
   if(!m.g.visible||!m.frames.visible)continue;
   m.frames.traverseVisible(o=>{
    if(o.userData.stickIndex==null)return;
    const [key,kind,len,x,y,u,v]=sticks[o.userData.stickIndex];
    const stock=!!deckData.modules[key]?.some(([a,b])=>x>=a&&u<=b);
    if(!!o.userData.standard!==stock||(o.material.color.getHex()===0xff51ab)!==(active&&stock))throw Error('Wrong standard highlight '+key+' '+kind);
    if(stock&&kind==='rail'&&y===0)stockCount++
   })
  }
  if(overlays!==faces||active&&mode==='frame'&&stockCount!==count)throw Error('Standard module coverage '+[overlays,stockCount])
 },[count,faces]);
 await p.evaluate(()=>{showMode('frame');$('mask').checked=true;update()});
 const before=await camera();
 await p.keyboard.down('f');await p.keyboard.down('f');await p.keyboard.up('f');await check(10,0);await p.screenshot({path:'check-standards.jpg',quality:90});
 if(before!==await camera())throw Error('F changed viewpoint');
 await p.evaluate(()=>{$('mask').checked=false;update()});await check(6,0);
 await p.evaluate(()=>{$('mask').checked=true;showMode('skin',true)});await check(10,10);
 await p.evaluate(()=>{showMode('show');go('eye')});await check(10,10);
 const walkCamera=await camera();
 await p.locator('#markStandards').click();await check(0,0);
 if(walkCamera!==await camera())throw Error('Standards changed Walk');
 await p.evaluate(()=>{showMode('show');go('aud')});
}
await checkStandardMarks();
await p.locator('#walk').click();await p.keyboard.down('w');await p.waitForTimeout(300);await p.keyboard.up('w');console.log('walk',await p.evaluate(()=>[walk,focus.z]));await p.locator('#tour').click();await p.waitForTimeout(500);console.log('tour',await p.evaluate(()=>tour));await p.locator('#tour').click();await p.setViewportSize({width:412,height:815});await p.locator('#close').click();await p.locator('#home').click();await p.screenshot({path:'mobile.jpg',quality:90});await compareModes();
await p.evaluate(()=>{showMode('frame');$('mask').checked=true;update()});
await p.locator('#markStandards').click();
if(!await p.evaluate(()=>$('standardStatus').innerText.includes('10 of 10')))throw Error('Phone standards');
await p.screenshot({path:'check-phone-pink.jpg',quality:92});await p.locator('#markStandards').click()
}finally{await b.close()}})()
