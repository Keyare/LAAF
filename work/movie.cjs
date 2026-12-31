const fs=require('fs'),path=require('path'),pw=require('playwright'),{spawn}=require('child_process'),{once}=require('events');process.chdir(__dirname);
let fps=24,scenes=[
['House centre','Liars at a Funeral','Theatre NorthWest    /    Scenic design by Hans Saefkow','show',5,[-93,96,450,0,58,-142,42],[76,93,400,0,55,-147,43]],
['House right','Looking into the alcove','Four arched entrances flank the casket platform.','show',4,[340,102,200,0,60,-133,53],[211,77,244,0,55,-151,49]],
['On stage','Entrance 1   /   Stage right','Camera at 64 in.    •    Furniture positions are approximate.','show',5,[-218,64,-98,-42,49,-156,72],[-100,64,-76,27,48,-158,68]],
['On stage','Downstage centre','The raised platform is 14 ft wide. Its 9 in. rise is scaled only.','show',4,[-68,64,-35,0,56,-182,67],[62,64,-45,0,51,-173,67]],
['On stage','Entrance 3   /   Stage left','Looking back across the playing area.','show',4,[145,64,-190,-4,42,-145,77],[98,64,-183,-44,41,-123,72]],
['Sightline check','Looking down from the house','Orange marks the rear opening. Check visibility from the actual seats.','show',5,[0,151,237,0,40,-198,32],[0,320,188,0,32,-197,22]],
['Scenic carpentry','Wall skins','Nine wall faces, six pillars and four masks    /    Sheet IDs on each blank','skin',4,[-269,291,360,0,70,-143,46],[72,252,359,0,71,-143,45]],
['Scenic carpentry','Behind the flats','1×4 concept only    /    Bracing and anchorage need a separate design.','frame',4,[197,203,-620,0,66,-154,51],[-112,230,-620,0,67,-141,49]],
['Platform study','Proposed plywood framing','Trial 16 in. grid    /    Confirm support and connections before use.','deck',4,[-81,175,15,0,6,-160,40],[0,266,-100,0,7,-167,38]],
['Access study','Hidden entrance behind the casket','Confirm the threshold, door swing, clear opening and assisted exit.','access',5,[127,91,-360,0,20,-224,52],[15,52,-369,0,16,-236,50]],
['Production review','Liars at a Funeral','1,900 lb static subtotal    /    Support design and load rating still required.','show',5,[-115,367,301,0,61,-149,44],[0,132,428,0,58,-154,42]]
];
(async()=>{let b=await pw.chromium.launch({channel:'msedge',args:['--enable-unsafe-swiftshader','--no-first-run']});try{
let p=await b.newPage({viewport:{width:1280,height:720}});p.on('pageerror',e=>console.log('ERR',e));await p.goto(require('url').pathToFileURL(path.resolve('../outputs/Liars-Set-Walkthrough.html')).href);await p.evaluate(()=>{document.body.classList.add("clean");size();window.bk=document.createElement('canvas');bk.width=1280;bk.height=720;window.cx=bk.getContext('2d');$('number').checked=false;});
let ff=spawn(path.resolve('node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe'),['-loglevel','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',''+fps,'-i','-','-vcodec','libx264','-threads','3','-crf','17','-pix_fmt','yuv420p','-preset','veryfast','-movflags','+faststart','walk-v2.mp4'],{stdio:['pipe','inherit','inherit'],windowsHide:true});
let start=Date.now();for(let [j,sc] of scenes.entries()){let n=sc[4]*fps;for(let i=0;i<n;i++){
let data=await p.evaluate(([j,i,n,sc])=>{let [cap,ttl,sub,md,tm,a,b]=sc;const u=.5-.5*Math.cos(Math.PI*i/(n-1));if(!i){layer=md==='deck'?'frame':'top';mode=md;plan=walk=solo=false;choice=null;update()}marker.visible=j===5;pose(['',...a.map((v,k)=>v+u*(b[k]-v))]);paint();let c=cx,gr=c.createRadialGradient(640,365,70,640,365,760);gr.addColorStop(0,'#344852');gr.addColorStop(1,'#0c161e');c.fillStyle=gr;c.fillRect(0,0,1280,720);c.drawImage(can,0,0);let g=c.createLinearGradient(0,532,0,720);g.addColorStop(0,'#08121a00');g.addColorStop(.55,'#08121ae3');g.addColorStop(1,'#08121a');c.fillStyle=g;c.fillRect(0,532,1280,188);
c.fillStyle='#101d25e6';c.fillRect(34,28,283,36);c.font='bold 14px Segoe UI';c.fillStyle='#abebd9';c.fillText(('0'+(j+1)).slice(-2)+'    /    '+cap.toUpperCase(),50,51);c.fillStyle='#f6f2e4';c.font='34px Georgia';c.fillText(ttl,42,643);c.fillStyle='#cee0e2';c.font='19px Segoe UI';c.fillText(sub,44,679);c.font='bold 13px Segoe UI';c.fillStyle='#f1c891';c.fillText('FOR REVIEW ONLY',1101,679);c.fillStyle='#8edcc6';c.fillRect(0,716,1280*(j+u)/11,4);c.fillStyle='rgba(7,15,21,'+Math.max(0,1-Math.min(i,n-i-1)/7)+')';c.fillRect(0,0,1280,720);return bk.toDataURL("image/jpeg",.93).split(',')[1]},[j,i,n,sc]);let buf=Buffer.from(data,'base64');if(i===n/2)fs.writeFileSync('v'+j+'.jpg',buf);if(!ff.stdin.write(buf))await once(ff.stdin,'drain')}
console.log(sc[1],(Date.now()-start)/1000)}
ff.stdin.end();console.log('encoded',await once(ff,'exit'))
}finally{await b.close()}})()
