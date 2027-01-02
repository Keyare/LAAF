// Study 15 measurement harness. Use ONLY on trusted local project code.
// It executes the HTML library and builders. It does not start a browser.
// See README.md for scope, limits, review holds and commands.


function model(html){
  const [,library,page]=html.split('<script>');
  const cut=(a,b)=>{let i=page.indexOf(a),j=page.indexOf(b,i+1);if(i<0||j<0)throw Error('Scene boundary moved. Inspect '+a);return page.slice(i,j)};
  const code=cut('const T=THREE','if(location.protocol')+cut('const group=','function tex(')+'function tex(){return new T.Texture()}\n'+cut('let seed=', 'let maskJoint=');
  const lib=library.split('</script>')[0];
  const execute=new Function('document','exports','module','window','globalThis','tools','load','store','notify','text','console',lib+'\n;const THREE=exports;\n'+code+'\nscene.updateMatrixWorld(true);return {T,aZone,backing,qFrame,qStudy,walls,built,deckOnly,mod,alt,rims,feet,fascia,props,coffin,table,easel,sticks,deckData,cuts,shopLayout,trimRange,scene,poly,US};');
  return execute({getElementById:()=>({})},{},{},undefined,{},undefined,undefined,undefined,undefined,undefined,{warn(){},error(){},log(){}});
}

function audit(r){
 const {T,deckData:deck,sticks}=r,parts=[],byId={},e=.0005;
 const names=['casket','table','chair-1','chair-2','fold-1','fold-2','fold-3','fold-4','fold-5','easel'];
 const snap=n=>+n.toFixed(5);
 function hull(points){
  const p=Array.from(new Map(points.map(([x,y,z])=>[[snap(x),snap(z)].join(','),[x,z]])).values()).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  const half=points=>{const a=[];for(const c of points){
    while(a.length>1){let b=a.at(-1),v=a.at(-2);if((b[0]-v[0])*(c[1]-v[1])-(b[1]-v[1])*(c[0]-v[0])>1e-7)break;a.pop()}a.push(c)
   }return a.slice(0,-1)};
  return [...half(p),...half(p.reverse())]
 }
 function add(o,group,layer,n){
  const u=o.userData,k=u.stickIndex,s=sticks[k],p=o.geometry.attributes.position;
  const pts=Array.from({length:p.count},(_,i)=>new T.Vector3().fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld).toArray());
  const bb=new T.Box3().setFromPoints(pts.map(a=>new T.Vector3(...a)));
  const low=bb.min.toArray(),high=bb.max.toArray();
  const id=s?s[0]+'/'+s[1]+'/'+(k+1):u.backing?.id||u.qStudy?.id||u.part||u.deckPiece||u.fascia||u.recess||u.surround||u.pillarSkin||u.closureSkin||
   (u.arch?group+'/arch'+u.arch.x+'/'+u.back+(u.arch.u??u.arch.z??''):u.wedge?u.wedge+'/block'+u.y:group+'/'+layer+n);
  const prism=(o.geometry.type==='BoxGeometry'&&pts.every(v=>Math.min(Math.abs(v[1]-low[1]),Math.abs(v[1]-high[1]))<e))||!!(u.wedge||u.profile||u.closureSkin||u.part);
  const name=byId[id]?id+'#'+(n+1):id;
  const piece={name,group,layer,base:s?s[0]:group,type:s?s[1]:u.frameKind||u.back||o.geometry.type,prism:!!prism,poly:hull(pts),low,high,contacts:[],clashes:[]};
  parts.push(piece);byId[name]=piece
 }
 function scan(o,group,layer){
  let n=0;o.traverse(q=>{
   if(!q.isMesh||q.geometry.type==='PlaneGeometry')return;
   if(layer==='finish'&&(q.userData.finish||q.userData.recess||q.userData.arch))return;
   add(q,group,layer,++n)
  })
 }
 for(const m of r.walls){
  scan(m.frames,m.key,'frame');scan(m.skins,m.key,'skin');scan(m.beauty,m.key,'finish')
 }
 for(const [k,layer] of [['rims','frame'],['feet','frame'],['mod','deck'],['alt','alternative'],['fascia','wrap']])scan(r[k],'platform',layer);
 scan(r.qFrame,'platform','alternative');
 r.props.children.forEach((q,n)=>scan(q,names[n]||'prop'+n,'prop'));
 // Separating axes for convex upright prisms only. A point or
 // line in common does not give face bearing. No implied fasteners.
 function axes(a){return a.map(([x,z],i)=>{let [u,v]=a[(i+1)%a.length],d=Math.hypot(x-u,z-v);return [(z-v)/d,(u-x)/d]})}
 function span(p,[a,b]){let s=p.map(([x,z])=>a*x+b*z);return [Math.min(...s),Math.max(...s)]}
 function overlap(a,b){return Math.min(a[1],b[1])-Math.max(a[0],b[0])}
 function hit(a,b){
  const y=overlap([a.low[1],a.high[1]],[b.low[1],b.high[1]]);
  if(y< -e||[0,2].some(i=>Math.min(a.high[i],b.high[i])<Math.max(a.low[i],b.low[i])-e))return 0;
  let face=null;
  for(const ax of [...axes(a.poly),...axes(b.poly)]){
   const v=overlap(span(a.poly,ax),span(b.poly,ax));
   if(v< -e)return 0;
   if(v<=e)face=ax
  }
  if(!face)return y>e?2:1;
  if(y<=e)return 0;
  const [x,z]=face,along=[z,-x];
  const aa=span(a.poly,face),bb=span(b.poly,face),v=(Math.max(aa[0],bb[0])+Math.min(aa[1],bb[1]))/2;
  const edge=p=>span(p.filter(([u,w])=>Math.abs(u*x+w*z-v)<=2*e),along);
  return overlap(edge(a.poly),edge(b.poly))>e?1:0
 }
 const clashes=[],touches=[],exceptions=[],primary=parts.filter(p=>p.prism&&!['finish','prop','alternative'].includes(p.layer));
 for(let i=0;i<primary.length;i++)for(let j=0;j<i;j++){
   let a=primary[i],b=primary[j],v=hit(a,b);if(!v)continue;
   const key=v===1?'contacts':'clashes';a[key].push(b.name);b[key].push(a.name);
   (v===1?touches:clashes).push([a.name,b.name])
 }
 const intersects=(a,b)=>a.some(x=>b.some(y=>x.contacts.includes(y.name)));
 const check=(ok,s)=>{if(!ok)exceptions.push(s)};
 for(const [k,other] of [[2,['W1','W3']],[4,['M1','W3','W5']],[6,['W5','W7']],[10,['W9','W11']],[12,['M4','W11','W13']],[14,['W13','W15']]]){
  const here=primary.filter(q=>q.group==='W'+k&&q.layer==='frame');
  for(const j of other){
   const there=primary.filter(q=>q.group===j&&q.layer==='frame');
   check(intersects(here,there),'No frame face W'+k+' to '+j);
   if(j==='W5'||j==='W11'){
    const blocks=here.filter(q=>q.name.includes('/block'));
    check(blocks.length===4&&blocks.every(b=>intersects([b],there)&&intersects([b],here)),'Block seats W'+k)
   }
   if(j==='W7'||j==='W9')for(const f of ['F','S'])for(const y of [.375,96,152.625]){
    const atY=q=>q.low[1]<y&&q.high[1]>y;
    check(intersects(here.filter(q=>q.base==='W'+k+f&&atY(q)),there.filter(atY)),'W'+k+f+' to '+j+' row '+y)
   }
  }
 }
 for(const p of deck.legs){
  const b=byId[p.id];check(Math.abs(b.low[1])<=e&&Math.abs(b.high[1]-deck.rise+deck.top)<e,'Leg height '+p.id);
  for(const c of p.corner||[])check(b.contacts.includes(c),'Corner '+p.id+' / '+c)
 }
 for(const p of deck.members)check(Math.abs(byId[p.id].high[1]-deck.rise+deck.top)<e,'Seat height '+p.id);
 const free=deck.legs.filter(q=>!byId[q.id].contacts.some(s=>deck.members.some(m=>m.id===s))).map(q=>q.id);
 const propHits=[],decorHits=[],finish=parts.filter(p=>p.prism&&p.layer==='finish');
 for(const p of parts.filter(p=>p.prism&&p.layer==='prop'))for(const w of primary.concat(finish))if(hit(p,w)===2)propHits.push([p.name,w.name]);
 for(const p of finish)for(const w of primary)if(p.group!==w.group&&hit(p,w)===2)decorHits.push([p.name,w.name]);
 // Comparisons against separate records. Until the source of the arch
 // offsets is reconciled, report both frame and fitted-face dimensions.
 const doors=r.walls.filter(m=>m.d!=null).map(m=>{
  const [l,u]=r.trimRange(m.id,m.w);
  const drawn=r.shopLayout.doors.find(x=>x[0]===m.key)?.[1];
  const face=m.d+16-l;
  return {wall:m.key,frame:m.d+16,face,drawn,delta:drawn-face,ends:[l,m.w-u]}
 });
 const guide=r.aZone.children.find(o=>o.isMesh&&o.material.transparent&&o.geometry.type==='BoxGeometry');
 check(!!guide,'Access envelope missing or restructured');
 const path=guide?new T.Box3().setFromObject(guide,true):null;
 const route=path&&{top:path.max.y,head:byId.H01.low[1],sillToPlatform:r.US-byId.FH.high[2],endD:path.max.z-r.US,
   headIncursion:Math.max(0,Math.min(...['x','y','z'].map((k,i)=>overlap([path.min[k],path.max[k]],[byId.H01.low[i],byId.H01.high[i]]))))};
 const bare=primary.filter(q=>q.layer==='frame');
 const rearMissing=bare.filter(q=>q.name.startsWith('SR')&&Math.abs(q.low[2]-r.US+.125)<e&&!q.contacts.some(s=>s.startsWith('W8/'))).map(q=>q.name);
 const framing=bare.filter(x=>x.group==='platform');
 // Trace each real two-panel seam at <=1/8 in pitch on both sides.
 // This only finds geometric seats at 1/8 inch from the joint.
 const contains=(p,x,z)=>p.every(([u,v],i)=>{
  const [a,b]=p[(i+1)%p.length];return (a-u)*(z-v)-(b-v)*(x-u)>=-1e-6
 });
 const seams=[];
 for(const pair of [r.mod,r.alt]){
  const layout=pair===r.mod?'deck':'alternative';
  const seatList=layout==='deck'?framing:r.qStudy.members.map(m=>byId[m.id]);
  const panels=pair.children.map(q=>[q.userData.id,q.children[0].userData.bounds]);
  for(const [a,m] of panels)for(const [b,n] of panels)for(const i of [0,2]){
   if(m[i+1]!==n[i])continue;
   const j=2-i,lo=Math.max(m[j],n[j]),hi=Math.min(m[j+1],n[j+1]);
   if(!(lo<hi))continue;
   let samples=0,misses=0;const seats=new Set();
   for(let t=lo+1/16;t<hi;t+=.125){
    const ps=[-.125,.125].map(d=>i===0?[m[1]+d,r.US+t]:[t,r.US+m[3]+d]);
    if(!ps.every(([x,z],k)=>contains(byId[k?b:a].poly,x,z)))continue;
    samples++;
    const under=ps.map(([x,z])=>seatList.filter(q=>contains(q.poly,x,z)));
    for(const q of under.flat())seats.add(q.name);
    if(under.some(v=>!v.length))misses++
   }
   if(samples)seams.push({layout,a,b,samples,misses,seats:[...seats]})
  }
 }
 const skinStops=[];
 for(const m of r.walls.filter(m=>!m.pillar)){
  const [l,h]=r.trimRange(m.id,m.w);
  for(const x of [l,h])if(x>0&&x<m.w){
   const line=sticks.filter(([w,k,len,a,y,u])=>w===m.key&&['stile','corner'].includes(k)&&x>=a&&x<=u);
   skinStops.push([m.key,snap(x),line.length])
  }
 }
 const sheets=r.walls.flatMap(m=>(m.fitted||m.panels).map(p=>[p.id,m.key,p.sheet,p.face||'face',snap(p.w),p.h]));
 const caseGroups=parts.filter(q=>q.layer==='prop').reduce((map,p)=>{
  map[p.group]=Math.min(map[p.group]??Infinity,p.low[1]);return map
 },{});
 const inventory={};
 for(const q of parts)inventory[q.layer]=(inventory[q.layer]||0)+1;
 const summary={inventory,doors,route,rearMissing,seams,skinStops,caseGroups,meshes:parts.length,prisms:primary.length,touches:touches.length,clashes,exceptions,free,propHits,decorHits};
 return {parts,byId,summary,sheets}
}


// Dated assembly keys are explained in assemblies.md. Preserve the layer
// prefix because mask M1, deck M1 and cut IDs are different things.
function family({name:n,layer:l,group:g}){
 if(l==='prop')return g==='casket'?'ACT':'PROPS';
 if(l==='finish')return 'DRESS';
 if(l==='alternative')return 'ALT';
 if(l==='wrap')return 'BEND';
 if(g==='platform'){
  if(/^[JED]\d\d$/.test(n))return 'POST';
  return /^M/.test(n)?'RISER':'CURVE'
 }
 if(n.includes('/arch'))return 'ARCH';
 if(/^SR/.test(n))return 'SR';
 if(/^M/.test(g))return 'MASK';
 if(/^W(2|4|6|10|12|14)$/.test(g))return 'PILL';
 if(g==='W8'){
  if(['H01','FH'].includes(n))return 'ACT';
  if(/^(A\d\d|F[LRB]|N[12])/.test(n))return 'BOX';
  return 'HEAD'
 }
 return /^W(3|7|9|13)$/.test(g)?'ENTRY':'FLAT'
}
function checkBacking(r,a){
 let misses=[],n=0,seen=0;
for(const m of r.walls.filter(m=>!m.pillar)){
 let face=r.sticks.filter(([w])=>w===m.key).map(([,,,x,y,a,b])=>[x,y,a,b]),
 rear=m.key==='W8'?r.deckData.recess.frames.filter(k=>k.face==='back').map(({box:[x,y,,w,h]})=>[x,y,x+w,y+h]):[];
 for(const p of r.backing.filter(p=>p.wall===m.key))(p.role==='rear'?rear:face).push([p.x,p.y,p.x+p.w,p.y+p.h]);
 const edge=(x,y,X,Y,rearOnly=false)=>{
  let total=Math.max(Math.abs(X-x),Math.abs(Y-y)),K=Math.ceil(total*16);
  for(let i=0;i<K;i++){
   const a=x+(X-x)*(i+.5)/K,b=y+(Y-y)*(i+.5)/K;
   n++;
   if(!(rearOnly?rear:face).some(([lo,bm,hi,tp])=>a>=lo&&a<=hi&&b>=bm&&b<=tp))misses.push([m.key,a,b])
  }
 };
 for(let z of [1/16,1/4]){
  const [l,h]=r.trimRange(m.id,m.w);
  for(const x of [l+z,h-z])edge(x,0,x,m.h);
  if(m.d!=null)for(const x of [m.d+z,m.d-z,m.d+32-z,m.d+32+z])edge(x,86.25,x,m.h);
  if(m.key==='W8'){
   for(const x of [69.25-z,184+z])edge(x,9,x,93);
   for(const x of [65.5-z,187.75+z])edge(x,93,x,101);
   for(const x of [77.375-z,175.875+z])edge(x,101,x,109);
   edge(69.25,9-z,78.5,9-z);edge(174.75,9-z,184,9-z);
   edge(65.5,93-z,69.25,93-z);edge(184,93-z,187.75,93-z);
   edge(65.5,101+z,77.375,101+z);edge(175.875,101+z,187.75,101+z);
   edge(77.375,109+z,175.875,109+z);
   for(const k of r.deckData.recess.skins.filter(k=>k.face==='back')){
    const [x,y,,w,h]=k.box;
    for(const c of [x+z,x+w-z])edge(c,y,c,y+h,true)
   }
  }
 }
}
for(const p of r.backing){
 const s=a.byId[p.id].contacts.filter(c=>a.byId[c].layer==='frame');
 if(s.length<2)misses.push([p.id,s]);
 else seen++;
}
return {sites:n,contactPairs:seen,misses:misses.length,example:misses.slice(0,5)}
}

function review(r,a,pages){
 const {summary:s,parts,byId:b}=a;
 const check=(ok,t)=>{if(!ok)s.exceptions.push(t)};
 s.backing=checkBacking(r,a);
 check(!s.backing.misses&&s.backing.contactPairs===138,'Backing edge or contact');
 for(const layout of ['deck','alternative']){
  const rows=s.seams.filter(x=>x.layout===layout);
  check(rows.length===(layout==='deck'?10:9)&&rows.every(x=>x.samples>0&&!x.misses),'Seam checks '+layout)
 }
 for(const leg of r.deckData.legs){
  const actual=b[leg.id].contacts.filter(x=>r.deckData.members.some(m=>m.id===x));
  check(actual.sort().join()===leg.sideSeats.slice().sort().join(),'Side seat '+leg.id)
 }
 check(parts.length===Object.keys(b).length,'Non-unique mesh key');
 check(pages.length===53&&pages[13].includes('G03')&&pages[45].includes('F10')&&pages[10].includes('P08')&&
  pages.slice(46).every((x,i)=>x.includes('C0'+(i+1))),'Re-index shop pages');
 // Only trust this PDF extractor on the known ReportLab page structure.
 for(const d of s.doors){
  const label=pages[13].split('\n'+d.wall+'\n')[1]?.split('″')[0];
  const inches=label?.split(' ').reduce((n,q)=>{const [x,y=1]=q.split('/');return n+x/y},0);
  d.pdf=inches;
  const lines=pages[13].split('\n'+d.wall+'\n')[1]?.split('\n')||[];
  d.pins=[2,3].map(i=>lines[i]?.split('″')[0].split(' ').reduce((n,q)=>{const [x,y=1]=q.split('/');return n+x/y},0));
  const offset=Math.sqrt(16*16-8.5*8.5);
  d.pinErrors=d.pins.map((x,i)=>x-d.face-(2*i-1)*offset);
  check(d.pins.every(Number.isFinite),'Missing PDF pins '+d.wall);
  check(Number.isFinite(inches)&&Math.abs(inches-d.drawn)<=1/32,'PDF/embedded G03 offset '+d.wall)
 }
 for(const [mask,flat] of [['M2','W7'],['M3','W9']])for(const h of [24,48,72]){
  const at=p=>p.layer==='frame'&&p.low[1]<h&&p.high[1]>h;
  check(parts.some(p=>p.group===mask&&at(p)&&p.contacts.some(id=>b[id].group===flat&&at(b[id]))),mask+' to '+flat+' at '+h)
 }
 const remaining=new Set(parts.filter(p=>p.prism&&p.layer==='frame').map(p=>p.name));
 const groups=[];
 while(remaining.size){
  const walk=[remaining.values().next().value];remaining.delete(walk[0]);
  for(const id of walk)for(const x of b[id].contacts)if(remaining.delete(x))walk.push(x);
  groups.push(walk)
 }
 groups.sort((a,b)=>b.length-a.length);
 s.largestFrameGroup=groups[0].length;
 s.otherFrameGroups=groups.slice(1);
 // Local coordinates from the model's stick table. Interrogate a point
 // 1/16 inch inside a cut, away from the horizontal rail rows. This is
 // only a screen for missing support on the parent flat.
 s.edgeProbes=[];
 for(const m of r.walls.filter(m=>!m.pillar))for(const p of (m.fitted||m.panels)){
  for(const y of [60,110])if(y>p.y&&y<p.y+p.h){
   for(const pos of ['L','R']){
    const x=pos==='L'?p.x+1/16:p.x+p.w-1/16;
    if(!r.sticks.some(([k,t,len,x0,y0,x1,y1])=>k===m.key&&t!=='backer'&&x>x0&&x<x1&&y>y0&&y<y1)&&!r.backing.some(q=>q.wall===m.key&&q.role!=='rear'&&q.x<x&&q.x+q.w>x&&q.y<y&&q.y+q.h>y))
     s.edgeProbes.push([p.id,pos,y])
   }
  }
 }
 s.mantelLand=r.backing.filter(p=>p.role==='mantel'&&p.y===109);
 check(s.mantelLand.length===3,'109 inch land');
 check(!s.otherFrameGroups.some(g=>g.length===2&&g[0].startsWith('SR')),'Isolated column base pair');
 s.route.casketNear=Math.min(...parts.filter(q=>q.group==='casket'&&q.low[1]<s.route.top&&q.high[1]>0).map(q=>q.low[2]))-r.US;
 s.route.liner=b.FH.low[1];
 s.route.guideToProp=s.route.casketNear-s.route.endD;
 s.route.floorRise=r.deckData.rise;
 s.sections=Object.fromEntries([...new Set(parts.map(family))].map(x=>[x,parts.filter(p=>family(p)===x).length]));
 return s
}
function register(a){
 const {parts,byId:b,summary:s,sheets}=a;
 const rows=[['layer','item','group','assembly','type','minX','minY','minZ','maxX','maxY','maxZ','test','candidate_faces','penetration_candidates','attachment','sheet','fittedW','H']];
 const mat=new Map();
 for(const [x,y] of s.decorHits.concat(s.propHits,s.clashes)){
  for(const [k,v] of [[x,y],[y,x]]){if(!mat.has(k))mat.set(k,[]);mat.get(k).push(v)}
 }
 const rounded=n=>Math.round(n*100000)/100000;
 for(const p of parts){
  const test=!p.prism?'outside SAT':p.layer==='finish'||p.layer==='prop'?'proxy screen':'prism';
  rows.push([p.layer,p.name,p.group,family(p),p.type,...p.low.map(rounded),...p.high.map(rounded),test,
   test==='prism'?p.contacts.join(' '):'unassessed',(mat.get(p.name)||[]).join(' '),'UNVERIFIED','','',''])
 }
 for(const [id,g,sheet,face,w,h] of sheets){
  rows.push(['cut',id,g,family({name:id,group:g,layer:'skin'}),face,'','','','','','','blank','see parent wall','','UNVERIFIED',sheet,w,h])
 }
 return rows.map(row=>row.map(q=>/[",\n]/.test(q)?'"'+String(q).replace(/"/g,'""')+'"':q).join(',')).join('\n')+'\n'
}


// ReportLab ASCII85 / Flate / single byte font extraction for these shop pages only.

const decode=p=>{
 const objects=Object.fromEntries([...p.matchAll(/(?:^|\n)(\d+) 0 obj\n([\s\S]+?)\nendobj/g)].map(m=>[m[1],m[2]]));
 function a85(s){let n=0,i=0,b=[];for(let c of s.split("~")[0].replace(/\s/g,'')){if(c==='z'){b.push(0,0,0,0);continue}n=n*85+c.charCodeAt(0)-33;if(++i===5){b.push(n>>>24,n>>>16&255,n>>>8&255,n&255);n=i=0}}if(i){for(let j=i;j<5;j++)n=n*85+84;b.push(...[n>>>24,n>>>16&255,n>>>8&255,n&255].slice(0,i-1))}return b}
 function unzip(data){
 let i=16,out=[];const bits=n=>{let u=i>>3,r=((data[u]|(data[u+1]<<8)|(data[u+2]<<16))>>>(i&7))&((1<<n)-1);i+=n;return r};
 function tree(l){let t=[],c=0;for(let k=1;k<=15;k++){c<<=1;t[k]={};for(let j=0;j<l.length;j++)if(l[j]===k)t[k][c++]=j}return ()=>{let v=0;for(let k=1;k<=15;k++){v=(v<<1)|bits(1);if(t[k][v]!==undefined)return t[k][v]}throw Error('invalid code')}}
 let last=0;while(!last){last=bits(1);let kind=bits(2),l,d;if(kind===0){i=(i+7)&~7;let k=bits(16);bits(16);while(k--)out.push(bits(8));continue}
 if(kind===1){l=tree(Array.from({length:288},(_,k)=>k<144?8:k<256?9:k<280?7:8));d=tree(Array(32).fill(5))}
 else if(kind===2){let a=bits(5)+257,b=bits(5)+1,c=bits(4)+4,ls=Array(19).fill(0);for(let k of [16,17,18,0,8,7,9,6,10,5,11,4,12,3,13,2,14,1,15].slice(0,c))ls[k]=bits(3);let g=tree(ls),v=[];while(v.length<a+b){let n=g();if(n<16)v.push(n);else v.push(...Array(n===16?3+bits(2):n===17?3+bits(3):11+bits(7)).fill(n===16?v.at(-1):0))}l=tree(v.slice(0,a));d=tree(v.slice(a))}else throw Error('kind');
 while(1){if(out.length>13000000)throw Error('too long');let n=l();if(n<256)out.push(n);else if(n===256)break;else{n-=257;let len=[3,4,5,6,7,8,9,10,11,13,15,17,19,23,27,31,35,43,51,59,67,83,99,115,131,163,195,227,258][n]+bits(n===28?0:Math.max(0,(n>>2)-1)),m=d(),dist=[1,2,3,4,5,7,9,13,17,25,33,49,65,97,129,193,257,385,513,769,1025,1537,2049,3073,4097,6145,8193,12289,16385,24577][m]+bits(Math.max(0,(m>>1)-1));while(len--)out.push(out[out.length-dist])}}}return out}
 function stream(id){let o=objects[id],s=o.split('\nstream\n')[1].split('\nendstream')[0],a=o.includes('ASCII85Decode')?a85(s):Array.from(s,c=>c.charCodeAt(0)),b=o.includes('FlateDecode')?unzip(a):a,r=[];for(let i=0;i<b.length;i+=25000)r.push(String.fromCharCode(...b.slice(i,i+25000)));return r.join('')}
 let pages=[...objects[2].matchAll(/(\d+) 0 R/g)].map(x=>+x[1]).map(id=>stream(+objects[id].match(/\/Contents (\d+)/)[1]));
 return {objects,pages,stream}
};

const pdfText=({objects:o,pages:p,stream})=>{let ids=[...o[2].matchAll(/(\d+) 0 R/g)].map(x=>+x[1]);return p.map((src,i)=>{let pg=o[ids[i]],fonts={},obj=o[pg.match(/\/Font (\d+)/)?.[1]]||pg;for(let [,name,id]of obj.matchAll(/\/(F\S+) (\d+) 0 R/g)){let u=o[id]?.match(/\/ToUnicode (\d+)/);if(!u)continue;let dict={};for(let [,c,d]of stream(u[1]).matchAll(/<([\da-fA-F]{2})>\s*<([\da-fA-F]{4})>/g))dict[parseInt(c,16)]=String.fromCharCode(parseInt(d,16));fonts[name]=dict}
let a=[],font;for(let t of src.matchAll(/\/(F\S+) [\d.]+ Tf|\(((?:\\.|[^\\)])*)\)\s*Tj/g)){if(t[1]){font=fonts[t[1]];continue}a.push(t[2].replace(/\\([0-7]{1,3}|.)/g,(_,n)=>/^\d/.test(n)?(font?.[parseInt(n,8)]||String.fromCharCode(parseInt(n,8))):n))}return a.join('\n')})};

function project(r,view,L=680,H=300){
 const {T}=r,cols=new Uint8Array(L*H*3),zbuffer=new Float64Array(L*H).fill(-1e6);
 const norm=new T.Vector3(...view.dir).normalize(),u=new T.Vector3(...(view.up||[0,1,0])),right=u.cross(norm).normalize(),up=norm.clone().cross(right),scale=L/view.width;
 for(let j=0;j<L*H;j++)cols.set([20,31,40],j*3);
 const draw=(a,b,c,tint)=>{
  let x0=Math.max(Math.floor(Math.min(a.x,b.x,c.x)),0),x1=Math.min(Math.ceil(Math.max(a.x,b.x,c.x)),L-1);
  let y0=Math.max(Math.floor(Math.min(a.y,b.y,c.y)),0),y1=Math.min(Math.ceil(Math.max(a.y,b.y,c.y)),H-1);
  const n=(b.y-c.y)*(a.x-c.x)+(c.x-b.x)*(a.y-c.y);
  if(Math.abs(n)<.00001)return;
  const w=new T.Vector3().subVectors(b,a).cross(new T.Vector3().subVectors(c,a)).normalize(),k=.52+.42*Math.abs(w.z)+.06*w.y;
  for(let y=y0;y<=y1;y++)for(let x=x0;x<=x1;x++){
   const i=((b.y-c.y)*(x-c.x)+(c.x-b.x)*(y-c.y))/n;
   const j=((c.y-a.y)*(x-c.x)+(a.x-c.x)*(y-c.y))/n;
   if(i<0||j<0||i+j>1)continue;
   const d=i*a.z+j*b.z+(1-i-j)*c.z,ix=y*L+x;
   if(d<=zbuffer[ix]||d>view.clip)continue;
   zbuffer[ix]=d;cols.set([(tint>>16)*k,((tint>>8)&255)*k,(tint&255)*k].map(Math.round),ix*3)
  }
 };
 const origin=new T.Vector3(...view.centre);
 function mesh(o){
  if(!o.isMesh||o.geometry.type==='PlaneGeometry')return;
  let g=o.geometry,p=g.attributes.position,s=g.index,tint=o.material.color?.getHex()||0xdbad71;
  if(o.material.map)tint=0xb7c7bb;
  if(view.free?.includes(o.userData.part))tint=0xff365f;
  let xyz=Array.from({length:p.count},(_,i)=>{
   let a=new T.Vector3().fromBufferAttribute(p,i).applyMatrix4(o.matrixWorld).sub(origin);
   return new T.Vector3(L/2+right.dot(a)*scale,H/2-up.dot(a)*scale,norm.dot(a)*scale)
  });
  const v=i=>xyz[s?s.getX(i):i];
  for(let j=0;j<(s?s.count:p.count);j+=3)draw(v(j),v(j+1),v(j+2),tint)
 }
 const groups=[];
 if(!view.platform)for(let m of r.walls){
  if(view.only&&!view.only.includes(m.key))continue;
  groups.push(m.frames);
  if(view.skin)groups.push(m.skins);
  if(view.dressed)groups.push(m.beauty)
 }
 if(!view.only){groups.push(r.feet,r.rims);if(view.skin||view.dressed)groups.push(view.alt?r.alt:r.mod,r.fascia)}
 if(view.dressed)groups.push(r.props);
 for(const g of groups)g.traverse(mesh);
 return {L,H,cols}
}

const views=[{"centre":[0,73,-150],"width":590,"dir":[0,0.18,1],"dressed":true},{"centre":[0,73,-150],"width":590,"dir":[0,0,1]},{"centre":[0,73,-150],"width":590,"dir":[0,0.12,-1]},{"centre":[0,0,-153],"width":587,"dir":[0,1,0],"up":[0,0,-1]},{"centre":[0,0,-174],"width":246,"dir":[0,-1,0],"up":[0,0,1],"platform":true},{"centre":[0,47,-241],"width":230,"dir":[0,0,1],"clip":1,"only":["W8"]}];

const png=({L,H,cols})=>{
 const bytes=n=>[n>>>24,(n>>>16)&255,(n>>>8)&255,n&255],encode=s=>[...s].map(x=>x.charCodeAt(0));
 let file=[137,80,78,71,13,10,26,10],table=Array.from({length:256},(_,i)=>{let c=i;for(let j=0;j<8;j++)c=c&1?(c>>>1)^0xedb88320:c>>>1;return c});
 function chunk(id,b){let data=encode(id).concat(b),c=-1;for(let v of data)c=table[(v^c)&255]^(c>>>8);file=file.concat(bytes(b.length),data,bytes(c^-1))}
 chunk('IHDR',[...bytes(L),...bytes(H),8,2,0,0,0]);
 let z=[120,1],a=1,b=0,buf=[];
 for(let i=0;i<H;i++){buf.push(0,...cols.slice(3*i*L,3*(i+1)*L));if(buf.length>39000||i===H-1){let n=buf.length;z.push(i===H-1?1:0,n&255,n>>8,(~n)&255,((~n)>>8)&255,...buf);for(const v of buf){a=(a+v)%65521;b=(b+a)%65521}buf=[]}}
 chunk('IDAT',z.concat(bytes((b<<16)+a)));chunk('IEND',[]);return 'data:image/png;base64,'+Buffer.from(file).toString('base64')};


function run(read,args,write){
 const r=model(read('outputs/Liars-Set-Walkthrough.html'));
 const a=audit(r);
 const pdf=read('outputs/Liars-Carpentry-Study.pdf','latin1');
 const s=review(r,a,pdfText(decode(pdf)));
 const csv=register(a);
 for(const [file,data] of Object.entries({layout:r.shopLayout,platform:r.deckData,sticks:r.sticks,skins:r.cuts,backing:r.backing,alternate15:r.qStudy})){
  if(JSON.stringify(JSON.parse(read('work/'+file+'.json')))!==JSON.stringify(data))s.exceptions.push(file+' differs from viewer');
 }
 if(args.includes('--csv')){console.log(csv.trimEnd());return 0}
 const changed=read('review/components15.csv').replace(/\r\n/g,'\n')!==csv;
 if(args.includes('--views')) for(let i=0;i<views.length;i++){
  const v={...views[i],free:s.free};
  write('laaf-review-'+(i+1)+'.png',png(project(r,v,960, i===4?510:420)).split(',')[1])
 }
 const flags=[];
 if(changed)flags.push('Component inventory or contact change');
 if(s.clashes.length)flags.push('Core penetration');
 if(s.free.length)flags.push('Posts without member contact');
 if(s.route?.headIncursion>0)flags.push('Access conflict');
 if(s.doors.some(d=>Math.abs(d.delta)>1/32||d.pinErrors.some(x=>Math.abs(x)>1/32)))flags.push('Arch datum or pin conflict');
 if(s.seams.some(x=>x.layout==='deck'&&x.misses))flags.push('Deck bearing probe misses');
 if(s.edgeProbes.length||!s.mantelLand.length)flags.push('Check skin backing');
 if(s.otherFrameGroups.some(g=>g.length===2&&g[0].startsWith('SR')))flags.push('Isolated surround pairs');
 if(s.propHits.length||s.decorHits.length)flags.push('Review proxy hits');
 const log=read('review/README.md');
 const issues=log.split(/\r?\n/).filter(row=>/^\| [A-Z]{1,3}\d{2} \| (?:CRITICAL|MAJOR|MODERATE|MINOR|UNVERIFIED) \|/.test(row));
 const open=issues.filter(row=>!row.includes('| VERIFIED |')).map(x=>x.split('|')[1].trim());
 if(!issues.length||!log.includes('**Release decision · CLEARED**')||open.length)flags.push('Panel clearance outstanding');
 console.log(JSON.stringify({...s,decorHits:args.includes('--pairs')?s.decorHits:s.decorHits.length,changed,open,flags},null,2));
 return s.exceptions.length||s.clashes.length||changed||args.includes('--gate')&&flags.length?1:0
}
if(require.main===module){
 const fs=require('node:fs'),path=require('node:path');
 const read=(p,enc='utf8')=>fs.readFileSync(path.join(__dirname,'..',p),enc);
 const write=(p,s)=>fs.writeFileSync(p,Buffer.from(s,'base64'),{flag:'wx'});
 process.exitCode=run(read,process.argv.slice(2),write)
}
module.exports={model,audit,review,register,run};
