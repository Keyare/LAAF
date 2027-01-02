// Study 15 • coordination symbols in world inches. These are visible through
// the bare frame. No dot encodes a screw count, gauge, drill point or capacity.
const connections=(()=>{
 const group3=group(scene),zones=[],layers={},paints={floor:0x99ffdc,post:0x8ad7ff,free:0xff8851,tie:0xe2b2ff,head:0xffaf68,base:0xffcc64,brace:0xff8496};
 for(const k in paints)layers[k]=group(group3);
 group3.visible=false;
 const snap=x=>Math.round(x*10000)/10000;
 const mark=(kind,key,v,mate,wall=key)=>{
  const p={kind,key,wall,mate,x:snap(v.x),y:snap(v.y),d:snap(v.z-US)};
  zones.push(p);
  const dot=ball(layers[kind],v.x,v.y,v.z,kind==='head'?3.6:2.25,2.25,2.25,
    new T.MeshBasicMaterial({color:paints[kind],depthTest:false,depthWrite:false,transparent:true,opacity:.93}));
  dot.userData.zone=p;dot.renderOrder=14
 };
 const at=(m,x,y,d)=>m.g.localToWorld(V(x,y,-d));
 scene.updateMatrixWorld(true);
 for(const m of walls){
  m.frames.traverse(q=>{
   const i=q.userData.stickIndex;if(i==null)return;
   const [id,type,len,x,y,u]=sticks[i];
   if(type==='rail'&&y===0)mark('floor',id+' / '+(i+1),q.localToWorld(V(0,0,0)),'stage floor',m.key)
  });
  if(m.d!=null){
   const datum=shopLayout.entrances[m.key],offset=shopLayout.doors.find(p=>p[0]===m.key)[1];
   if(datum[0]!==m.d||datum[1]!==trimRange(m.id,m.w)[0]||Math.abs(m.d+16-datum[1]-offset)>.0001)throw Error('G03 datum '+m.key)
  }
  for(const q of m.cornerBlocks||[])mark('tie',m.key+' · block',new T.Box3().setFromObject(q,true).getCenter(V()),m.id<8?'W5':'W11',m.key);
 }
 for(const p of deckData.legs)mark(p.sideSeats?.length?'post':'free',p.id,V(p.x,1,US+p.d),'floor / '+(p.sideSeats?.join(' + ')||'no side seat'),'deck');
 const w8=wallBy('W8');
 for(const q of deckData.surround.rearLands||[])mark('base',q.id,at(w8,q.x,q.y,.125),'W8 rear access','W8');
 for(const [x,k] of [[78.5,'left'],[174.75,'right']])mark('head','Head · '+k,at(w8,x,93,-.125),'W8 support required','W8');
 // Marks on the mating *area*. These are not hardware positions.
 for(const [k,x,other] of [['W1',48,'W1'],['W15',30.5,'W15'],['W5',48,'W5'],['W11',16.125,'W11'],['W8',44.375,'W8'],['W8',207.625,'W8'],['W8',78.5,'head'],['W8',174.75,'head'],['W8',0,'W7'],['W8',252,'W9'],['M1',48,'M1'],['M4',23,'M4'],['M2',48,'M2'],['M3',7.75,'M3']]){
  const m=wallBy(k);
  mark('tie',k+' · unit joint',at(m,x,other==='head'?120:m.h/2,1.875),other,k)
 }
 for(const [k,x,z,wall] of [['M1',71,2,'W4'],['M4',0,2,'W12'],['M1',67.375,0,'W3'],['M4',3.625,0,'W13'],['M2',55.75,2,'W7'],['M3',0,2,'W9']]){
  const m=wallBy(k);for(const y of [24,48,72])mark('tie',k+' · '+y+'″',at(m,x,y,z),wall,k)
 }
 for(const [k,x,mate] of [['W1',78.5,'W2'],['W15',0,'W14'],['W3',0,'W2'],['W13',50.25,'W14'],['W3',50.25,'W4'],['W13',0,'W12'],['W7',0,'W6'],['W9',72.4375,'W10']]){
  const m=wallBy(k);for(const y of [.375,96,m.h-.375])mark('tie',k+' · return',at(m,x,y,1.875),mate,k)
 }
 // Reserve swing/working space to discuss restraint. No brace lumber is
 // specified. Restrict proposed rear checks to actual frame edges away from
 // the four openings and the concealed entrance.
 for(const [k,x] of [['W1',47.625],['W15',30.875],['W8',44],['W8',208],['M1',.375],['M4',70.625],['M2',.375],['M3',55.375]]){
  const m=wallBy(k),v=[at(m,x,.25,3.625),at(m,x,Math.min(94,m.h-2),3.625),at(m,x,.25,33.625)];
  const line=new T.LineLoop(new T.BufferGeometry().setFromPoints(v),new T.LineBasicMaterial({color:paints.brace,depthTest:false,transparent:true,opacity:.92}));
  layers.brace.add(line);line.renderOrder=13;
  mark('brace',k+' · survey',v[2],'30″ space trial only',k)
 }
 const modes=[
  ['Floor screws',['floor','post','free'],'Mint marks flat and pillar bottom rails. Blue marks posts with side contact. Orange marks posts without it. Check both feet at entrances. Confirm floor construction and underside services.'],
  ['Wall joints',['tie','head','base'],'Purple marks joints between frames, returns, wedges and masks. Gold marks rear fastening access at the W8 surround. Orange marks both unsupported head ends. Review bearing before lifting.'],
  ['Bracing',['brace','head'],'Pink triangles reserve 30″ of rear working space at candidate locations. Check against the surveyed stage, travel and emergency routes. Temporary and final restraints need separate design.'],
  ['Skin backing',[],'Yellow-green pieces provide staple lands between rows. Hold I over one to read its ID and size. Attach to bare timber with screws before applying skin. See C03–04.']
 ];
 let view=0;
 const api={zones,active:false,sync(text){
  if(mode!=='frame'||pillarView||boxView||maskJoint)api.active=false;
  const show=api.active;group3.visible=show;
  $('fixings').classList.toggle('on',show);$('fixings').setAttribute('aria-pressed',String(show));
  if(!show)return;
  const [title,which,info]=modes[view];
  for(const [k,g] of Object.entries(layers)){
   g.visible=which.includes(k);
   for(const o of g.children){
    const key=o.userData.zone?.wall;
    o.visible=key==='deck'?!solo:key?!!wallBy(key)?.g.visible:!solo&&$('mask').checked
   }
  }
  if(!solo)$('title').innerText=title;
  $('over').innerText='CONNECTIONS   /   REVIEW ONLY';
  text[0]=title;text[1]=info+'<br><br><b>Review locations only.</b> Symbols do not prescribe holes or fastener quantities. Screw the frames and floor connections. Use pneumatic staples for the skins. See C01–04.';
  $('switches').replaceChildren();
  modes.forEach(([name],i)=>chip(name,i===view,()=>{view=i}));
  for(const [name,id] of [['Plan','plan'],['Rear','back'],['3D','structure']])chip(name,preset===id,()=>go(id));
  chip('Exit connections',false,()=>showMode('frame',true))
 }};
 $('fixings').onclick=()=>{
  const enable=!api.active;
  showMode('frame',true);api.active=enable;view=0;
  if(enable)$('number').checked=false;
  update()
 };
 return api
})();
