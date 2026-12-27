function clock(){$('figcaption time').textContent=new Date().toLocaleTimeString('en-GB',{timeZone:'Europe/Warsaw',hour:'2-digit',minute:'2-digit'})}
clock();setInterval(clock,10000);
const face=$('#face');
const reduced=matchMedia('(prefers-reduced-motion: reduce)');
const printCard=$('#print'),paper=$('.paper');
// CSS reveals the portrait independently, even if scripts load after the turn.
const arrival=paper.getAnimations().find(a=>a.animationName==='arrival');
const finishArrival=()=>paper.classList.remove('arriving');
if(arrival)arrival.finished.then(finishArrival,finishArrival);
else finishArrival();
const portraitStart=face.src, portraitSources=face.srcset;
const frames=new Map();
const allowPrefetch=!navigator.connection?.saveData;
function frame(n,preload=false){
 if(!frames.has(n)){
  const img=new Image();
  if(preload)img.fetchPriority='low';
  if(n===0 && portraitSources){
   img.sizes=face.sizes;
   img.srcset=portraitSources;
  }
  img.src=n===0?portraitStart:'media/small/p'+n+'.webp';
  frames.set(n,img);
 }
 return frames.get(n);
}
let current=0,target=0,last=0,raf=0,dx=0,dy=0,x=0,y=0;
function displayFrame(n){
 if(face.dataset.n===String(n))return;
 if(n===0 && portraitSources)face.srcset=portraitSources;
 face.src=n===0?portraitStart:frame(n).src;
 if(n!==0)face.removeAttribute('srcset');
 face.dataset.n=n;
}
const stops=[[-180,39],[-145,58],[-90,92],[-45,111],[0,137],[35,158],[90,185],[125,192],[140,199],[141,26],[180,39]];
function step(now){
 const dt=Math.min(36,now-last||16);last=now;
 const k=1-Math.exp(-dt/100);
 dx+=(x-dx)*k;dy+=(y-dy)*k;
 printCard.style.setProperty('--ry',dx*5+'deg')
 printCard.style.setProperty('--rx',-dy*4+'deg')
 const delta=(target-current+328.5)%219-109.5;
 const speed=Math.min(Math.abs(delta),dt*.235,Math.max(dt*.035,Math.abs(delta)*(1-Math.exp(-dt/70))));
 const next=Math.abs(delta)<.6?target:(current+Math.sign(delta)*speed+219)%219;
 const n=Math.round(next)%219,pic=n===0 && current===0 ? face : frame(n);
 // Warm only the next part of the current turn, not the entire 219-frame sequence.
 if(allowPrefetch && Math.abs(delta)>speed+1 && !turning && !pendingTheme && !themeWave){
  const direction=Math.sign(delta);
  for(let ahead=1;ahead<=Math.min(12,Math.abs(delta)-speed);ahead++){
   frame((n+direction*ahead+219)%219,true);
  }
 }
 if(pic.naturalWidth){
  current=next;
  displayFrame(n);
 }else if(pic.complete){current=next}
 raf=current!==target||Math.abs(x-dx)+Math.abs(y-dy)>.002?requestAnimationFrame(step):0;
}
function start(){if(!raf){last=performance.now()-16;raf=requestAnimationFrame(step)}}
function track(e){
 if(reduced.matches||turning||paper.classList.contains('arriving')||printCard.getAttribute('aria-pressed')==='true'||e.pointerType==='touch')return;
 const r=printCard.getBoundingClientRect();
 if(r.bottom<0)return;
 const u=e.clientX-r.left-r.width/2,v=e.clientY-r.top-r.height*.355;
 x=Math.tanh(u/(r.width*1.35));y=Math.tanh(v/r.height);
 const angle=Math.atan2(v,u)*180/Math.PI;
 const i=Math.max(1,stops.findIndex(([a])=>a>=angle)),[a,f]=stops[i-1],[b,g]=stops[i];
 const distance=Math.hypot(u,v)/r.width;
 if(distance<.08)target=0;
 else if(distance>.135)target=Math.round(f+(g-f)*(angle-a)/(b-a));
 frame(target);start();
}
function reset(){
 if(reduced.matches){displayFrame(0);current=dx=dy=0}
 x=y=0;target=0;start()
}
face.dataset.n='0';
window.addEventListener('pointermove',track,{passive:true});
document.documentElement.addEventListener('pointerleave',reset);
window.addEventListener('blur',reset);
window.addEventListener('pointercancel',reset);
reduced.addEventListener('change',reset);

function duration(start,end,now=new Date()){
 const [y,m]=start.split('-').map(Number);
 const [yy,mm]=end?end.split('-').map(Number):[now.getFullYear(),now.getMonth()+1];
 const months=(yy-y)*12+mm-m+1;
 const years=Math.floor(months/12),rest=months%12;
 const ua=root.lang==='uk';
 const suffix=ua?({one:'рік',few:'роки',many:'років',other:'року'}[new Intl.PluralRules('uk').select(years)]):(years===1?'yr':'yrs');
 return [years?years+' '+suffix:'',rest?rest+' '+(ua?'міс.':rest===1?'mo':'mos'):''].filter(Boolean).join(' ');
}
function updateDates(){
 for(const el of all('.dates'))el.querySelector('b').textContent=duration(el.dataset.start,el.dataset.end)
}
updateDates();
setInterval(updateDates,3600000);
document.addEventListener('visibilitychange',updateDates);
let turning=false;
function flip(e){
 paper.classList.remove("arriving");
 if(turning)return;
 const rect=printCard.getBoundingClientRect();
 const a=e.detail?(e.clientX-rect.left)/rect.width-.5:.45;
 const b=e.detail?(e.clientY-rect.top)/rect.height-.5:0;
 const from=printCard.getAttribute('aria-pressed')==='true'?180:0;
 const direction=a<0?1:-1;
 const end=from+direction*180;
 const tilt=Math.max(-36,Math.min(36,b*90));
 const pose=(angle,pitch,z)=>'translateZ('+z+'px) rotateX('+pitch+'deg) rotateY('+angle+'deg)';
 const facing=from===0;
 if(facing&&!e.preview&&window.portfolioAnalyticsConsent&&!printCard.dataset.found){printCard.dataset.found='1';metric('event','easter_egg_found')}
 printCard.setAttribute('aria-pressed',String(facing));
 $('.reverse').setAttribute('aria-hidden',String(!facing));
 $('.front').setAttribute('aria-hidden',String(facing));
 const normalize=()=>{paper.style.transform=pose(facing?180:0,0,0);turning=false};
 if(reduced.matches||!paper.animate){normalize();return}
 turning=true;
 const animation=paper.animate([
 {transform:pose(from,0,0),offset:0},
 {transform:pose(from+direction*22,tilt*.85,34),offset:.18},
 {transform:pose(from+direction*90,tilt,85),offset:.46},
 {transform:pose(end+direction*3,-tilt*.09,9),offset:.88},
 {transform:pose(end,0,0),offset:1}
 ],{duration:760,easing:'cubic-bezier(.27,.03,.24,1)'});
 animation.onfinish=animation.oncancel=normalize;
}
printCard.addEventListener('click',flip);
printCard.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();if(!e.repeat)flip(e)}});
printCard.addEventListener('pointermove',e=>{
 if(printCard.getAttribute('aria-pressed')!=='true')return;
 const r=printCard.getBoundingClientRect();
 printCard.style.setProperty('--glint',Math.round(100*(e.clientX-r.left)/r.width)+'%')
});
function expandArchive(){if(location.hash==='#archive')$('.more').open=true}
addEventListener('hashchange',expandArchive);
expandArchive();


function initAlbum(){
 const folder=$('.album'),extras=$('#extras'),viewer=$('#viewer'),image=viewer.querySelector('img')
 const [prev,next,close]=viewer.querySelectorAll('button')
 let current,firstX
 let opening
 folder.onclick=()=>{
  const expand=folder.getAttribute('aria-expanded')!=='true'
  folder.setAttribute('aria-expanded',String(expand))
  const prior=extras.hidden?0:extras.getBoundingClientRect().height
  const gap=extras.hidden?'0px':getComputedStyle(extras).marginTop
  opening?.cancel()
  extras.hidden=false
  extras.inert=!expand
  const items=[...extras.children]
  items.forEach(item=>item.getAnimations().forEach(a=>a.cancel()))
  if(reduced.matches){extras.hidden=!expand;return}
  const timing={duration:expand?530:370,easing:'cubic-bezier(.22,.8,.24,1)'}
  const full=extras.offsetHeight
  opening=extras.animate([{height:prior+'px',marginTop:gap},{height:(expand?full:0)+'px',marginTop:expand?'38px':'0px'}],timing)
  items.forEach((item,i)=>{
   const from={opacity:0,translate:'0 -18px',scale:.91}
   const to={opacity:1,translate:'0 0',scale:1}
   item.animate(expand?[from,to]:[to,from],{
    ...timing,delay:expand?60+i*50:(items.length-i-1)*15,duration:expand?470:245,fill:'both'
   })
  })
  opening.onfinish=()=>{extras.hidden=!expand}
 }
 const snaps=[...all('.snap')]
 function show(index){
  const count=extras.hidden?3:snaps.length
  current=(index+count)%count
  const src=snaps[current].firstElementChild
  image.src=src.src
  image.alt=src.alt
  viewer.querySelector('output').textContent=(current+1)+' / '+count
 }
 snaps.forEach((snap,i)=>snap.onclick=()=>{show(i);viewer.showModal()})
 prev.onclick=()=>show(current-1)
 next.onclick=()=>show(current+1)
 close.onclick=()=>viewer.close()
 viewer.onclick=e=>{
  if(e.target!==image&&!e.target.closest('button'))viewer.close()
 }
 viewer.onkeydown=e=>{
  if(e.key==='ArrowRight')next.click()
  if(e.key==='ArrowLeft')prev.click()
 }
 image.ontouchstart=e=>firstX=e.touches[0].clientX
 image.ontouchend=e=>{
  printCard.style.setProperty('--ry',dx*5+'deg')
 printCard.style.setProperty('--rx',-dy*4+'deg')
 const delta=firstX-e.changedTouches[0].clientX
  if(Math.abs(delta)>50)show(current+Math.sign(delta))
 }
}
function initZip(){
 const zip=$('.zip'),pull=zip.querySelector('button'),secret=zip.querySelector('.secret')
 const sheets=zip.querySelectorAll('i'),canvas=zip.querySelector('canvas:not(.aurora)'),ctx=canvas.getContext('2d')
 const reduced=matchMedia('(prefers-reduced-motion: reduce)')
 let p=0,frame,start,initial,moved=false,opened=false,w,h,pointer
 function render(value){
  p=Math.min(1,Math.max(0,value))
  const tip=(w-27)*(1-p)+18*p
  zip.style.setProperty('--x',(tip-81+62*p)+'px')
  const rise=(h+24)*p,span=Math.min(155,w*.34),end=tip+span
  const curve='M0 '+h+' H'+tip+' C'+(tip+span*.43)+' '+h+' '+(end-span*.45)+' '+(h-rise)+' '+end+' '+(h-rise)+' H'+(w+span)
  ctx.clearRect(0,0,w,h*2)
  sheets.forEach((sheet,i)=>{
   sheet.style.clipPath='path("'+curve+' V-30 H0 Z")'
   ctx.save()
   if(i){ctx.translate(0,h*2);ctx.scale(1,-1)}
   const seam=new Path2D(curve)
   function line(offset,width,color,dashes=[]){
    ctx.save();ctx.translate(0,-offset);ctx.lineWidth=width;ctx.strokeStyle=color
    ctx.setLineDash(dashes);ctx.stroke(seam);ctx.restore()
   }
   line(10,22,'#06112977')
   line(8,16,'#101f37')
   line(15,1,'#c4daee',[4,4])
   line(10,1,'#425574')
   line(7,3,'#040b19')
   // Interleave the two rows of teeth and align each tooth to the tape.
   for(let x=i*4;x<w+10;x+=8){
    const t=Math.max(0,Math.min(1,(x-tip)/span))
    const y=h-rise*t*t*(3-2*t)
    const tx=tip+span*(1.29*t*(1-t)**2+1.65*t*t*(1-t)+t**3)
    ctx.save()
    ctx.translate(t>0&&t<1?tx:x,y)
    ctx.rotate(Math.atan2(-6*rise*t*(1-t),span*(1.29-1.86*t+1.92*t*t)))
    const metal=ctx.createLinearGradient(-2.6,0,2.6,0)
    ;['#374a64','#dfedfc','#f9fbfe','#879cb9','#40546b'].forEach((c,j)=>metal.addColorStop(j/4,c))
    ctx.fillStyle=metal;ctx.strokeStyle='#061327';ctx.lineWidth=.6
    ctx.beginPath();ctx.roundRect(-3.3,-9,6.6,6,1.5);ctx.fill();ctx.stroke()
    ctx.beginPath();ctx.roundRect(-1.85,-5,3.7,7.6,1.3);ctx.fill();ctx.stroke()
    ctx.restore()
   }
   ctx.restore()
  })
  const reveal=p>.97
  if(reveal&&opened&&window.portfolioAnalyticsConsent&&!zip.dataset.found){
   zip.dataset.found='1'
   metric('event','zipper_open')
  }
  zip.classList.toggle('opened',reveal)
  secret.inert=!reveal
  pull.setAttribute('aria-expanded',String(reveal))
  pull.setAttribute('aria-label',root.lang==='uk'?(reveal?'Застебнути':'Розстебнути'):(reveal?'Zip up':'Unzip'))
 }
 function settle(to){
  opened=to
  cancelAnimationFrame(frame)
  const from=p,t=performance.now()
  if(matchMedia('(prefers-reduced-motion: reduce)').matches)return render(+to)
  zip.classList.add("moving")
  function step(now){
   const f=Math.min(1,(now-t)/460)
   render(from+(+to-from)*(1-(1-f)**3))
   if(f<1)frame=requestAnimationFrame(step)
   else zip.classList.remove("moving")
  }
  frame=requestAnimationFrame(step)
 }
 zip.onpointerdown=e=>{
  if(!e.isPrimary||e.button!==0||(opened&&!pull.contains(e.target)))return
  cancelAnimationFrame(frame)
  start=e.clientX;initial=p;moved=false;pointer=e.pointerId
  zip.classList.add('dragging')
  zip.setPointerCapture(pointer)
 }
 zip.onpointermove=e=>{
  if(e.pointerId!==pointer)return
  const dx=start-e.clientX
  if(Math.abs(dx)>4)moved=true
  if(moved)render(initial+dx/(w-30))
 }
 function finish(e){
  if(e.pointerId!==pointer)return
  pointer=null
  zip.classList.remove('dragging')
  settle(e.type!=='pointerup'?opened:moved?p>.5:!opened)
 }
 zip.onpointerup=zip.onpointercancel=zip.onlostpointercapture=finish
 pull.onclick=e=>{if(!e.detail)settle(!opened)}
 function resize(){
  w=zip.clientWidth;h=zip.clientHeight/2
  const scale=Math.min(devicePixelRatio,2)
  canvas.width=w*scale;canvas.height=2*h*scale
  ctx.setTransform(scale,0,0,scale,0,0)
  render(p)
 }
 new ResizeObserver(resize).observe(zip)
 resize()
}
initAlbum()
const zipObserver=new IntersectionObserver(([entry],observer)=>{
 if(!entry.isIntersecting)return
 observer.disconnect()
 initZip()
},{rootMargin:'600px 0px'})
zipObserver.observe($('.zip'))
