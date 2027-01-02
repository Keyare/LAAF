// BK is a separate, removable skin-backing kit. Keep stock-flat sticks
// unchanged. Each rail/stile interval is a real piece, never a through cut.
// Wall coordinates are local inches. Positive depth runs upstage.
const backing=(()=>{
 const parts=[],face=.125,rip=1.5,th=.75;
 const add=(m,role,x,y,w,h,d=face,t=rip)=>{
  if(Math.min(w,h,t)<=0)throw Error('Bad backing dimensions at '+m.key);
  const id='BK'+String(parts.length+1).padStart(3,'0');
  const p={id,wall:m.key,role,x,y,d,w,h,t,length:Math.max(w,h)};
  const parent=role==='rear'?m.frames.children.find(n=>n.isGroup&&n.userData.inset):m.frames;
  const obj=box(parent,x+w/2,y+h/2,-d-t/2,w,h,t,0xc8ce64);
  obj.userData={backing:p,frameKind:'backing',layer:'frame'};
  outlineMesh(obj);parts.push(p)
 };
 // Subtract all crossing rails including the 1½-inch sheet seam.
 function vertical(m,role,x,lo,hi,rows,d=face){
  const cuts=rows.filter(([a,b,w,h])=>a<x+th&&a+w>x&&b<hi&&b+h>lo)
                 .map(([,b,,h])=>[b,b+h]).sort((a,b)=>a[0]-b[0]);
  for(const [bottom,top] of cuts){
   if(bottom>lo)add(m,role,x,lo,th,bottom-lo,d);
   lo=Math.max(lo,top)
  }
  if(hi>lo)add(m,role,x,lo,th,hi-lo,d)
 }
 for(const m of walls){
  if(m.pillar)continue;
  const rows=sticks.filter(([wall])=>wall===m.key).map(([,,,x,y,u,v])=>[x,y,u-x,v-y]);
  const [left,right]=trimRange(m.id,m.w);
  // W8 has a further 3⅝″ of bare wood outside each finished skin edge.
  if(left>=th||m.id===8)vertical(m,'edge',left,0,m.h,rows);
  if(m.w-right>=th||m.id===8)vertical(m,'edge',right-th,0,m.h,rows);
  // Both cut edges of the continuous centre skin need their own land on
  // the inner side of the two jambs. Stop at the rail above the formers.
  if(m.d!=null)for(const x of [m.d,m.d+32-th])
   vertical(m,'arch',x,86.25,m.h,rows);
  if(m.id!==8)continue;
  const [colL,colR,lower,upper]=deckData.surround.cutouts;
  const level=upper[1]+upper[3];
  // Lay the upper mantel skin on the entire ¾-inch edge of each rail.
  const sides=rows.filter(([x,y,w,h])=>x>=78.5&&x+w<=174.75&&y<=level&&y+h>=level+th)
                  .sort((a,b)=>a[0]-b[0]);
  if(sides.length!==4)throw Error('Recheck W8 head bays');
  for(let i=1;i<sides.length;i++){
   const l=sides[i-1][0]+sides[i-1][2],r=sides[i][0];
   add(m,'mantel',l,level,r-l,th,face,3.5)
  }
  // W8C/G step around the column and both caps. At the upper step, use
  // an existing flush splice backer where it covers the cut (left).
  // The lower two side clips straddle the 96-inch sheet seam without
  // cutting through it. Fit with full access before the wall is skinned.
  for(const [col,hand] of [[colL,-1],[colR,1]]){
   const colEdge=hand<0?col[0]:col[0]+col[2];
   const capEdge=hand<0?lower[0]:lower[0]+lower[2];
   const foot=col[1],cap=lower[1],step=upper[1];
   const edgeX=colEdge-(hand<0?th:0),clipX=capEdge-(hand<0?th:0);
   vertical(m,'relief',edgeX,0,cap-th,rows);
   vertical(m,'relief',clipX,cap,step,rows);
   const land=(y,probe,leftX,rightX)=>{
    const spans=rows.filter(([x,b,w,h])=>b<y+th&&b+h>y);
    const a=leftX??Math.max(...spans.map(([x,,w])=>x+w).filter(x=>x<=probe));
    const b=rightX??Math.min(...spans.map(([x])=>x).filter(x=>x>=probe));
    if(!Number.isFinite(a+b))throw Error('Recheck W8 trim land');
    add(m,'relief',a,y,b-a,th)
   };
   land(foot-th,colEdge,hand<0?colEdge:null,hand>0?colEdge:null);
   land(cap-th,capEdge);
   land(step,capEdge);
   const upperEdge=hand<0?upper[0]:upper[0]+upper[2];
   // Continue past the short edge to meet the next row. At each hand
   // the ¾-inch land butts the existing full-height jamb at the head.
   const next=rows.filter(([a,b,w])=>a<=upperEdge&&a+w>=upperEdge&&b>=level)
                  .map(([,b])=>b);
   if(!rows.some(([a,b,w,h])=>a<=upperEdge-th/2&&a+w>=upperEdge+th/2&&b<=step&&b+h>=level))
    vertical(m,'relief',upperEdge-th/2,step+th,Math.min(...next),rows)
  }
  // Rear lining stops against the return. Screw short cleats to the side
  // of the existing shared post, between rows, before covering the corner.
  const {frames,skins}=deckData.recess;
  for(const p of skins.filter(p=>['FB1','FB2','N1B','N2B'].includes(p.id))){
   const [x,y,d,w,h,t]=p.box;
   const grid=frames.filter(k=>k.face==='back'&&k.bay===p.bay)
                    .map(({box:[a,b,,u,v]})=>[a,b,u,v]);
   for(const a of [x,x+w-th]){
    if(p.id==='FB1'&&a!==x||p.id==='FB2'&&a===x)continue;
    vertical(m,'rear',a,y,y+h,grid,d+t)
   }
  }
 }
 return parts
})();
