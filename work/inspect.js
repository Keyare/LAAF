// Hold I. Resolve visible parts to their cut records, independent of the zoom.
const inspect=(()=>{
 const card=$('inspectCard'),caption=$('inspectStatus'),ray=new T.Raycaster(),point=new T.Vector2();
 const markerGroup=group(scene),tint=new T.MeshBasicMaterial({color:0xffd567,transparent:true,opacity:.57,depthWrite:false,side:T.DoubleSide,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});
 renderer.localClippingEnabled=true;
 const boards=new Map(deckData.members.map(p=>[p.id,p])),posts=new Map(deckData.legs.map(p=>[p.id,p]));
 const rear=new Map([...deckData.recess.frames,...deckData.recess.skins].map(p=>[p.id,p]));
 const blanks=new Map(cuts.map(p=>[p.id,p])),angles=new Map(shopLayout.angles.map(a=>[a.id,a.angle]));
 const tops=new Map([...mod.children,...alt.children].map(g=>[g.userData.id,g.children[0]]));
 const sectionNames={rail:'Rail',seam:'Skin joint',backer:'Stile splice',closure:'Sightline post',stile:'Upright',infill:'Intermediate upright',toggle:'Skin support',header:'Door header',plank:'Shelf board',corner:'Shared corner upright'};
 function inch(v){
  const n=Math.round(Math.abs(v)*16),i=Math.floor(n/16);let r=n%16,d=16;
  while(r&&r%2===0){r/=2;d/=2}
  return (n&&v<0?'−':'')+(r?(i?i+' ':'')+r+'/'+d:i)+'″'
 }
 const dims=(...v)=>v.map(inch).join(' × '),deg=v=>+(Math.round(v*10)/10)+'°';
 const side=x=>Math.abs(x)<1/32?'centreline':inch(Math.abs(x))+(x<0?' left':' right');
 const desc=(name,size,rows,note='',sheet='')=>({name,size,rows:rows.filter(r=>r&&r[1]),note,sheet});
 function orientation(k){
  const a=angles.get(k);
  return a==null?null:['Wall in plan',a===0?'Parallel to W8':Math.abs(a)===90?'90° to W8':deg(a)+' to W8']
 }
 const checkFit=k=>['W5','W11'].includes(k)?'Trial fit. Template both ends before cutting.':k==='W12'?'Confirm setback. Drawings differ at 9¼″ and 9½″.':'';
 function stick(o){
  const [key,kind,len,x,y,x1,y1]=sticks[o.userData.stickIndex],depth=o.scale.z,front=key.endsWith('F'),ret=key.endsWith('S');
  const wall=(front||ret)?key.slice(0,-1):key,step=['W4','W12'].includes(wall),up=['stile','infill','backer','corner'].includes(kind);
  const face=ret?(step?'Setback':'Return'):front?'Front':'Wall';
  const angle=ret&&!step?['Return','90° to front']:orientation(wall);
  if(kind==='closure')return desc(key+' · Sightline post',inch(len)+' high',[
   ['Stock','Full 1×4 blank'],['Bevel','30° along rear edge'],['Depths',deckData.sightlines.depths.slice(1).map(inch).join(' / ')]],
   'Support both return skins. Scribe against bare '+(key==='W4F'?'W5':'W11')+' before cutting.','W13');
  const seam=kind==='seam',splice=kind==='backer';
  const atJoint=['stile','corner'].includes(kind)&&[36,108].find(z=>z===y||z===y1);
  const note=seam?'Centre both sheet edges on the 1½″ face at 96″.':splice?'Back the proposed joint at '+inch((y+y1)/2)+'. Confirm splice details before building.':atJoint?'Staggered joint at '+inch(atJoint)+'. See the 16″ backing piece.':checkFit(wall)||(key==='W8'&&y1===153?'One continuous rail on this panel. Fits a 12′ board.':kind==='toggle'?'Horizontal backing for the face skin.':kind==='rail'&&(y===96||y1===96)?'Rail at the 96″ sheet seam.':'');
  return desc(key+' · '+sectionNames[kind],inch(len)+' long',[
   ['Stock',seam?(depth<3.5?'2×4 ripped to ':'2×4 · ')+dims(1.5,depth):depth===3.5?'1×4 · '+dims(.75,depth):'1×4 ripped to '+dims(.75,depth)],
   o.userData.standard&&['Reusable flat',dims(48,o.userData.standard)],
   [up?'Upright centre':'Span',up?inch((x+x1)/2)+' from '+face.toLowerCase()+' start':inch(x)+' – '+inch(x1)],
   [up?'Above floor':'Centre height',up?inch(y)+' – '+inch(y1):inch((y+y1)/2)],angle],(kind==='corner'?'One upright backs both faces. ':ret&&['W6','W10'].includes(wall)?'Fit to bare '+(wall==='W6'?'W7':'W9')+' before skinning. ':'')+note,front||ret?'F03 / W12':seam||splice||atJoint?'F08':wall==='W8'||wall.startsWith('M')?'F02':'F01')
 }
 function wallSkin(p){
  const blank=blanks.get(p.id),m=wallBy(p.wall),trim=blank.w!==p.w;
  const face=({front:'Front skin',side:'Return skin',back:'Setback skin'})[p.face]||'Face skin';
  const arch=m.d!=null&&p.x===m.d&&p.w===32, niche=p.id==='W8C'||p.id==='W8G';
  return desc(p.id+' · '+face,dims(p.w,p.h),[
    ['Material','⅛″ skin · Sheet '+blank.sheet],
    trim&&['Gross blank',dims(blank.w,blank.h)],
    ['Bottom edge',inch(p.y)+' above floor'],
    p.face==='side'?['Return','90° to front']:orientation(p.wall),
    arch&&['Rough opening','32″ wide · 84¼″ crown'],arch&&['Lined spring','31¾″ · check clear width'],
    niche&&['Niche','13″ wide · 6½″ radius']],
    arch?'Half ellipse. Spring at 75¾″, rise 8½″. Bend the liner across the grain.':
    niche?'Spring at 78½″. Sill at 38¾″. Leave the top open for lighting.':checkFit(p.wall),
    arch||niche?'B02':p.face?'S04':trim?(['W7','W9'].includes(p.wall)?'W14':'W09'):'S01–03')
 }
 function inset(k){
  const p=rear.get(k),[x,y,d,w,h,t]=p.box, bay={F:'Alcove',N1:'Left niche',N2:'Right niche'}[p.bay];
  const skin=!!p.sheet,isHead=p.kind==='header',sill=p.kind==='plank',side=['L','R'].includes(p.face);
  const title=skin?({back:'Back skin',sill:'Sill skin'})[p.face]||'Return skin':sectionNames[p.kind];
  const size=skin?dims(side?t:w,p.face==='sill'?t:h):inch(p.length)+' long';
  const note=isHead?'On edge for a proposed top hinge. Confirm the leaf, hardware and clear passage.':p.kind==='corner'?'One post shared by the return and rear supports.':
    sill?(t<3.5?'Rip the rear shelf board to '+inch(t)+'.':'Lay flat across both side frames.'):
    skin&&side&&p.bay!=='F'?'Trim the front 3½″ above the 78½″ spring for the bent liner.':skin&&p.face==='back'?'Finish toward the audience.':'';
  return desc(k+' · '+title,size,[['W8',bay+(side?' · '+(p.face==='L'?'left':'right')+' return':'')],
   ['Material',skin?'⅛″ skin · Sheet '+p.sheet:isHead?'2×4 · '+dims(1.5,3.5):sill?'1×4 · '+dims(.75,t):'1×4 ripped to '+dims(.75,1.5)],
   ['Above floor',inch(y)+' – '+inch(y+h)],['Behind face',inch(d)+' – '+inch(d+t)]],note,'W05–07')
 }
 function archPart(data){
  const {wall,x,y,w,b,z,u}=data.arch,k=wall==='W8'?(x===50?'N1':'N2'):wall;
  const liner=deckData.recess.liners.find(q=>q.id===k);
  const form=data.back==='former',tie=data.back==='tie';
  return desc(k+' · '+(form?(z===-.875?'Front':'Back')+' former':tie?'Arch tie':'Bent liner'),
   form?dims(w,b+2):tie?dims(2,1.5,.75):dims(...liner.blank)+' blank',
   [['Material',form?'¾″ plywood':tie?'1×4 offcut':'⅛″ skin · Sheet '+liner.sheet],
    tie?['Centre',inch(x+w*u)+' from wall start']:['Spring',inch(y)+' above floor'],
    w===13?['Radius','6½″']:['Half ellipse','16″ run · 8½″ rise'],
    ['Crown',inch(y+b)+' above floor']],
   form?'Scribe to the opening. Leave 2″ above the crown.':tie?'One of three ties between the two formers.':'Short grain across the sheet. Trim to the opening.','B02–03')
 }
 function structure(id){
  const p=boards.get(id)||posts.get(id);
  if(p.role){
   const isEdge=p.role==='edge';
   return desc(id+' · '+({interior:'Corner leg',edge:'Edge leg',post:'Inner post'})[p.role],inch(p.height)+' high',[
    ['Stock','2×4 · '+dims(p.w,p.l)],['Centre',side(p.x)],['From W8',inch(p.d)+' forward'],
    [isEdge?'Skin face':'Wide face',deg(p.angle)+' to W8'],p.corner&&['Inside corner',p.corner.join(' + ')]],
    isEdge?(jointIds.includes(id)?'Skin joint. ':'')+'Narrow face follows the bend. Check floor screw and deck restraint before wrapping.':'Check floor screw access, deck restraint and side attachment where available.','P06 / P08')
  }
  const diagonal=p.kind==='diagonal',rib=p.kind==='rib',angle=Math.atan2(Math.abs(p.b[1]-p.a[1]),Math.abs(p.b[0]-p.a[0]))*180/pi;
  return desc(id+' · '+({rib:'Cross-rib',diagonal:'Shoulder diagonal',rail:'Platform rail',rim:'Straight rim',joint:'Centre support'})[p.kind],
    inch(p.length)+(p.fit?' centreline':' long'),[
     ['Stock',(rib?'2×4':'Plywood')+' · '+dims(p.width,p.height)],
     p.fit&&['Rough blank',inch(p.blank)],['Plan angle',deg(angle)+' to W8'],
     ['Above floor',inch(p.bottom)+' – '+inch(p.bottom+p.height)]],
     diagonal?'Ends meet perpendicular frame faces. Fit from the template. Plan angles are measured from the back edge.':
     rib?'On edge, flush with the frame top.':p.kind==='joint'?'Under the nose seam, up to '+centreLeg+'.':p.fit?'Allow for final fitting.':'',rib?'P08':'P04–07')
 }
 function topPanel(id){
  const [x1,x2,d1,d2]=tops.get(id).userData.bounds;
  const opt=/^[ABCD]/.test(id),tip=id==='D4'||id==='D5';
  const swing=!tip&&(x2>67||x1< -67),mid=d2>96||swing&&!['D1','D2'].includes(id);
  const width=id.startsWith('N')?65:x2-x1,depth=Math.min(114.5,d2)-d1;
  const [a,b]=shopLayout.arcs;
  const note=id==='C1'?'Whole standard riser. Keep all four edges square. Place the 48″ end at W8.':
    id==='D3'?'Sheet D. Centre the straight edge against C1. Swing from centreline '+inch(d1-b.centre[1])+' behind this seam. Check the full-size trace.':
    tip?'D4 and D5 share this offcut from sheet D. Reverse D4. Check the narrow tips and joint backing.':
    swing?'Side pivots are 47″ either side of centre and '+inch(a.centre[1])+' forward of W8. Check the trace.':
    mid?'The nose pivot is '+inch(-b.centre[1])+' behind W8 on centreline. Check the trace.':'Square edges. Full-size check before cutting.';
  return desc(id+' · '+(opt?'Alternate top':'Deck top'),tip?dims(47.875,23.75)+' shared blank':dims(width,depth)+(mid||swing?' blank':''),[
   ['Material','¾″ plywood'],['Back edge',inch(d1)+' from W8'],
   id==='D3'&&['Centre depth',inch(Math.max(...poly.map(p=>p[1]))-d1)],
   swing&&['Side radius',inch(a.radius)],mid&&['Nose radius',inch(b.radius)]],note,opt?'P03':'P01–02')
 }
 function wrap(id){
  const p=deckData.bends.strips.find(v=>v.id===id),straight=['F1','F6'].includes(id),[a,b]=shopLayout.arcs;
  return desc(id+' · Platform fascia',dims(p.blank,rise)+' blank',[
   ['Material','⅛″ skin · Sheet '+p.sheet],['Run',inch(p.length)],['Grain',p.grain==='short'?'Short · across 48″':'Long · along 96″'],
   !straight&&['Nominal radius',inch(p.grain==='short'?a.radius:b.radius)]],
    straight?'Straight return. Trim to fit.':'Bend continuously over the narrow post faces and deck edge. Check the template.','B01 / B03')
 }
 function resolve({object:o,point:q}){
  const u=o.userData;

  if(u.qStudy){
   const p=u.qStudy;
   return desc(p.id+' · '+p.unit+' · '+p.kind,dims(p.length,p.width,p.height),[['Material',p.material],['Layer','Four sheets only']],'Concept only. Fit trace ends. Support and restraint review outstanding.','C05–06')
  }
  if(u.backing){
   const p=u.backing;
   return desc(p.wall+' · '+p.id+' · '+p.role+' backing',dims(p.w,p.h,p.t),[
    ['From left',inch(p.x)],['Above floor',inch(p.y)],['Depth from face',inch(p.d)]],
    'Screw backing to timber before skinning. Check pneumatic staple land and tool access.','C03')
  }
  if(u.surround){
   const p=deckData.surround.parts.find(a=>a.id===u.surround),[x,y,d,w,h,t]=p.box;
   const unit={L:'Left column',R:'Right column',M1:'Lower mantel',M2:'Upper mantel'}[p.unit];
   return desc(unit+' · '+p.id,dims(p.length,p.width),[
    ['Part',p.note],['Stock',p.kind==='skin'?'⅛″ skin':'¾″ thick · 1×4'],['Above floor',inch(y)+' – '+inch(y+h)],
    ['From left',inch(x)]],'Confirm the profile and attachment points before cutting.','W10–11')
  }
  if(u.stickIndex!=null)return stick(o);
  if(u.arch)return archPart(u);
  if(u.recess)return inset(u.recess);
  if(u.closureSkin){
   const p=deckData.sightlines.skins.find(v=>v.id===u.closureSkin);
   return desc(p.id+' · Sightline return',dims(p.w,p.h)+' blank',[
    ['Skin','⅛″ · sheet '+p.sheet],['Base',inch(p.y)],['Long edge',inch(deckData.sightlines.depths[0])],['Rear bevel','30°']],
    'Scribe to the angled flat. The post backs the strip all the way to the wall.','W13')
  }
  if(u.pillarSkin)return wallSkin(blanks.get(u.pillarSkin));
  if(u.faceWall){
   const m=wallBy(u.faceWall),{x,y}=o.worldToLocal(q.clone());
   const p=m.panels.find(t=>x>=t.x-.001&&y>=t.y-.001&&x<=t.x+t.w+.001&&y<=t.y+t.h+.001);
   if(!p)return;
   const [l,r]=trimRange(m.id,m.w),cut=Math.min(r,p.x+p.w)-Math.max(l,p.x);
   const record=wallSkin(p);
   if(cut<p.w-.001){
    const blank=blanks.get(p.id);
    record.size=dims(cut,p.h);
    if(!record.rows.some(row=>row[0]==='Gross blank'))record.rows.push(['Gross blank',dims(blank.w,blank.h)]);
    const rear=m.id===7?p.x>=m.d+32:m.id===9&&p.x===0;
    const angled=[5,11].includes(m.id),entry=[7,9].includes(m.id);
    record.note=angled?'Scribe the outer skin at the bare bevelled post. Check the full-size fit.':
     entry?(rear?'Stop ⅛″ from the W8 end.':'Stop 4⅜″ from the pillar end. Check backing at the trimmed edge.'):
     'Fit after framing. Trim '+inch(blank.w-cut)+' from the '+(p.x<l?'left':'right')+' end.';
    record.sheet=angled?'W13':entry||p.wall.startsWith('M')?'W14':'W12'
   }
   if(p.wall==='W8'&&deckData.surround.cutouts.some(([x,y,w,h])=>p.x<x+w&&p.x+p.w>x&&p.y<y+h&&p.y+p.h>y)){
    record.size+=' blank';record.note+=' Leave the column or mantel contact area bare. See W10–11.'
   }
   return {...record,clip:[p.x,p.x+p.w,p.y,p.y+p.h]}
  }
  if(u.wedge)return desc(u.wedge+' · Triangular block','30° · 3⅝″ long edge',[
   ['Stock','2×4 · 1½″ thick'],['Legs','1 13/16″ × ≈ 3⅛″'],['Centre height',inch(u.y)]],
   'Set flat against the square end of '+(['W4','W6'].includes(u.wedge)?'W5':'W11')+'. Check backing and contact before cutting.','W09');
  if(u.part)return structure(u.part);
  if(u.fascia)return wrap(u.fascia);
  if(u.deckPiece)return topPanel(u.deckPiece);
  if(u.deckSurface){
   const x=q.x,d=q.z-US;
   if(q.y>=rise-.001){
    for(const g of mod.children){
     const [l,r,f,b]=g.children[0].userData.bounds;
     if(x>=l-.001&&x<=r+.001&&d>=f-.001&&d<=b+.001)
      return {...topPanel(g.userData.id),clip:[l,r,-b,-f],top:true}
    }
   }else if(d>.01&&q.y>0){
    // The finished shell has no seams. Recover the nearest point on a real strip.
    let best=.5,found;
    for(const p of deckData.bends.strips){
     for(let i=1;i<p.poly.length/2;i++){
      const [a,b]=p.poly[i-1],dx=p.poly[i][0]-a,dy=p.poly[i][1]-b;
      const t=Math.max(0,Math.min(1,((x-a)*dx+(d-b)*dy)/(dx*dx+dy*dy||1)));
      const delta=Math.hypot(a+t*dx-x,b+t*dy-d);
      if(delta<best){found=p.id;best=delta}
     }
    }
    if(found)return {...wrap(found),proxy:fascia.children.find(m=>m.userData.fascia===found)}
   }
  }
 }
 let active=false,pending=false,mouse=null,selection='',began=0,objects=[];
 function clear(){
  if(selection){markerGroup.clear();selection='';dirty=true}
  card.hidden=true;
 }
 function tagPart(o,c){
  markerGroup.clear();
  const meshes=c.proxy?[c.proxy]:o.userData.recess?objects.filter(m=>m.userData.recess===o.userData.recess):[o];
  let planes=[];
  if(c.clip){
   const [l,r,b,t]=c.clip;
   planes=[[1,0,0,-l],[-1,0,0,r],[0,1,0,-b],[0,-1,0,t]];
   if(c.top)planes.push([0,0,1,rise*-.999]);
   planes=planes.map(([x,y,z,k])=>new T.Plane(V(x,y,z),k).applyMatrix4(o.matrixWorld))
  }
  if(planes.length!==(tint.clippingPlanes||[]).length)tint.needsUpdate=true;
  tint.clippingPlanes=planes;
  for(const obj of meshes){
   obj.updateWorldMatrix(true,false);
   const hi=new T.Mesh(obj.geometry,tint);
   hi.matrixAutoUpdate=false;hi.matrix.copy(obj.matrixWorld);hi.renderOrder=100;
   markerGroup.add(hi)
  }
  dirty=true;
 }
 function show(o,c,x,y){
  const k=o.uuid+' '+c.name;
  if(k!==selection){
   selection=k;tagPart(o,c);
   const add=(el,tag,text)=>{const node=document.createElement(tag);node.textContent=text;el.append(node);return node};
   card.replaceChildren();
   add(card,'small',c.name);add(card,'strong',c.size);
   const list=add(card,'dl','');
   for(const [a,b] of c.rows){add(list,'dt',a);add(list,'dd',b)}
   if(c.note)add(card,'p',c.note);
   add(card,'span',c.sheet+'   ·   Release I to close');
   card.hidden=false
  }
  const w=card.offsetWidth,h=card.offsetHeight;
  const left=x+w+24<W?x+19:x-w-19;
  card.style.left=Math.max(6,Math.min(W-w-6,left))+'px';
  card.style.top=Math.max(6,Math.min(H-h-6,y-36))+'px';
 }
 function refresh(){
  if(!pending)return;
  pending=false;
  if(!mouse){clear();return}
  const r=can.getBoundingClientRect(),x=mouse.x-r.left,y=mouse.y-r.top;
  if(x<0||y<0||x>r.width||y>r.height){clear();return}
  point.set(x/r.width*2-1,1-y/r.height*2);
  ray.setFromCamera(point,cam);
  for(const hit of ray.intersectObjects(objects,false)){
   if(renderer.clippingPlanes.some(p=>p.distanceToPoint(hit.point)<0))continue;
   const c=resolve(hit);
   if(c){show(hit.object,c,x,y);return}
   // Visible furniture and trim block picking the part behind them.
   break
  }
  clear()
 }
 function begin(){
  active=true;began=performance.now();objects=[];
  root.classList.add('inspecting');caption.hidden=false;
  scene.updateMatrixWorld(true);
  scene.traverseVisible(o=>{
   if(!o.isMesh||o.userData.ghost||o.material.visible===false)return;
   if(o.material.transparent&&o.material.depthWrite===false)return;
   objects.push(o)
  });
  origin=null;touch.clear();pending=true
 }
 function end(){
  if(!active)return;
  active=false;if(tour)timer+=performance.now()-began;
  root.classList.remove('inspecting');caption.hidden=true;objects=[];clear()
 }
 const isI=e=>e.code==='KeyI'||e.key.toLowerCase()==='i';
 const stop=e=>{e.stopImmediatePropagation();e.preventDefault()};
 window.addEventListener('keydown',e=>{
  if(geoDialog.open||e.isComposing||e.ctrlKey||e.metaKey||e.altKey)return;
  if(e.target.matches?.('input:not([type=checkbox]),textarea,[contenteditable=true]'))return;
  if(isI(e)){stop(e);if(!active&&!e.repeat)begin()}
  else if(active){if(e.key==='Escape')end();stop(e)}
 },true);
 window.addEventListener('keyup',e=>{if(isI(e))end()},true);
 window.addEventListener('blur',end);
 document.addEventListener('visibilitychange',()=>{if(document.hidden)end()});
 window.addEventListener('pointerdown',e=>{if(active&&e.target!==can)end()},true);
 can.addEventListener('pointermove',e=>{
  mouse={x:e.clientX,y:e.clientY};
  if(active){stop(e);pending=true}
 },true);
 can.addEventListener('pointerleave',()=>{mouse=null;clear()});
 for(const type of ['pointerdown','pointerup','wheel','click','dblclick'])can.addEventListener(type,e=>{if(active)stop(e)},{capture:true,passive:false});
 return {get active(){return active},refresh,end,resolve}
})();
