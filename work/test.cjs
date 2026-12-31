const fs=require('fs'),path=require('path'),pw=require('playwright');process.chdir(__dirname);
(async()=>{let b=await pw.chromium.launch({channel:'msedge',args:['--enable-unsafe-swiftshader','--no-first-run','--disable-dev-shm-usage']});try{
let p=await b.newPage({viewport:{width:1536,height:868}});p.on('pageerror',e=>console.log('ERROR',e));p.on('console',msg=>{if(msg.type()==='error')console.log(msg.text().slice(0,200))});
await p.goto(require('url').pathToFileURL(path.resolve('../outputs/Liars-Set-Walkthrough.html')).href);await p.waitForTimeout(500);
await p.screenshot({path:'ui.jpg',quality:90});let data=await p.evaluate(()=>({sticks,walls:walls.length,objs:renderer.info.render.calls,views:Object.keys(views)}));console.log(data.walls,data.sticks.length,data.objs);fs.writeFileSync('sticks.json',JSON.stringify(data.sticks));
for(let [k,s] of [['house',"go('aud')"],['high',"go('bird')"],['framing',"showMode('frame');$('number').checked=false;go('back')"],['platform',"showMode('deck');exploded=true;update()"],['secret',"showMode('access')"],['entrance',"showMode('skin');isolate('W7')"],['seat',"$('eyeY').value='320';$('eyeZ').value='188';seatCheck(true)"],['side',"showMode('show');go('right')"]]){
let d=await p.evaluate(s=>{document.body.classList.add("clean");size();eval(s);paint();return renderer.domElement.toDataURL('image/jpeg',.94)},s);fs.writeFileSync(k+'.jpg',Buffer.from(d.split(',')[1],'base64'));console.log(k,d.length)}
await p.evaluate(()=>{document.body.classList.remove('clean');size();showMode('show')});
for(let sel of ['frame','skin','deck','access','show']){await p.locator('[data-mode="'+sel+'"]').click();await p.waitForTimeout(100);console.log(sel,await p.locator('#title').innerText())}
await p.locator('[data-mode="deck"]').click();
for(const k of ['Framing','Plan','Legs','3D','4 sheets','5 sheets']){
 await p.locator('#switches').getByText(k,{exact:true}).click({timeout:3000});
 let [n,l,f,top,alt,plan]=await p.evaluate(()=>[rims.children.length,feet.children.length,layer,mod.visible,altTop,window.document.querySelector('#switches').textContent]);
 if(n!==64||l!==26||(k==='Legs'&&f!=='feet')||(k==='Framing'&&f!=='frame')||(k==='5 sheets'&&!top)||(k==='4 sheets'&&!alt))throw Error('Platform view failed '+k);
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
await p.locator('#walk').click();await p.keyboard.down('w');await p.waitForTimeout(300);await p.keyboard.up('w');console.log('walk',await p.evaluate(()=>[walk,focus.z]));await p.locator('#tour').click();await p.waitForTimeout(500);console.log('tour',await p.evaluate(()=>tour));await p.locator('#tour').click();await p.setViewportSize({width:412,height:815});await p.locator('#close').click();await p.locator('#home').click();await p.screenshot({path:'mobile.jpg',quality:90})
}finally{await b.close()}})()
