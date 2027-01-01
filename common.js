// Load Clarity and GA4 only after explicit analytics opt-in on the live portfolio.
;(()=>{
 const live=location.protocol==='https:'&&['shain.one','www.shain.one'].includes(location.hostname)
 const preview=['localhost','127.0.0.1'].includes(location.hostname)&&new URLSearchParams(location.search).has('consent-preview')
 if(!live&&!preview)return
 const privacy=/\/privacy(?:-uk)?\.html$/.test(location.pathname)
 const excluded=!!document.querySelector('meta[name="robots"][content*="noindex" i]')
 if(excluded&&!privacy)return
 const blocked=navigator.doNotTrack==='1'||window.doNotTrack==='1'||navigator.globalPrivacyControl===true||/electron/i.test(navigator.userAgent)
 const key=preview?'preview.analytics.choice':'shain.analytics.v2'
 const ua=document.documentElement.lang==='uk'
 const text=(en,uk)=>ua?uk:en
 function read(){try{return localStorage.getItem(key)||(!preview&&localStorage.getItem('shain.analytics.v1')==='no'?'no':null)}catch{return null}}
 let choice=read()
 function start(){
  if(!live||excluded||blocked||choice!=='yes'||window.clarity)return
  window.portfolioAnalyticsConsent=true
  function clarity(){(clarity.q=clarity.q||[]).push(arguments)}
  window.clarity=clarity
  clarity('consentv2',{ad_Storage:'denied',analytics_Storage:'granted'})
  clarity('set','site_version','portfolio_v3')
  clarity('set','language',document.documentElement.lang)
  clarity('set','theme_actual',document.documentElement.classList.contains('dark')?'dark':'light')
  const end=document.querySelector('.story .proposal')
  const kind=document.body.hasAttribute('data-library')?'resources':end?'case':document.querySelector('.post,.journal')?'blog':document.querySelector('#home')?'home':'other'
  clarity('set','page_type',kind)
  const id='G-2448F9E529'
  window.dataLayer=window.dataLayer||[]
  function gtag(){window.dataLayer.push(arguments)}
  window.gtag=gtag
  gtag('consent','default',{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'})
  gtag('js',new Date())
  gtag('config',id,{allow_google_signals:false,allow_ad_personalization_signals:false,
   page_type:kind,site_version:'portfolio_v3',site_language:document.documentElement.lang})
  const google=document.createElement('script')
  google.async=true
  google.src='https://www.googletagmanager.com/gtag/js?id='+id
  document.head.append(google)
  metric('event',kind+'_open')
  const script=document.createElement('script')
  script.async=true
  script.src='https://www.clarity.ms/tag/wlahfoozk7'
  document.head.append(script)
  if(end && 'IntersectionObserver' in window){
   const observer=new IntersectionObserver(entries=>{
    if(entries.some(entry=>entry.intersectionRatio>=.25)){
     metric('event','case_end_seen')
     observer.disconnect()
    }
   },{threshold:.25})
   observer.observe(end)
  }
 }
 function deny(){
  window.portfolioAnalyticsConsent=false
  window.clarity?.('consentv2',{ad_Storage:'denied',analytics_Storage:'denied'})
  if(window.gtag){
   window['ga-disable-G-2448F9E529']=true
   window.gtag('consent','update',{analytics_storage:'denied'})
  }
  if(live)for(const name of ['_clck','_clsk','_ga','_ga_2448F9E529'])for(const domain of ['','; Domain=shain.one']){
   document.cookie=name+'=; Max-Age=0; Path=/; Secure; SameSite=Lax'+domain
  }
  if(window.clarity)location.reload()
 }
 const settings=document.createElement('button')
 settings.type='button'
 settings.className='consent-settings'
 settings.textContent=text('Analytics settings','Налаштування аналітики')
 document.querySelector('.footline a[href*="privacy"]')?.parentElement.append(settings)
 const card=document.createElement('section')
 card.className='consent-card'
 card.setAttribute('aria-label',text('Analytics settings','Налаштування аналітики'))
 const policy=(location.pathname.startsWith('/resources/')?'/':location.pathname.startsWith('/blog/')?'../':'')+(ua?'privacy-uk.html':'privacy.html')
 card.innerHTML='<p>'+text('Allow analytics cookies from Google Analytics and Microsoft Clarity, including session recordings by Clarity?','Дозволити аналітичні cookie Google Analytics і Microsoft Clarity та запис сеансів у Clarity?')+' <a href="'+policy+'">'+text('Privacy','Конфіденційність')+'</a></p><div><button type="button" value="no">'+text('Decline','Відхилити')+'</button><button type="button" value="yes">'+text('Allow','Дозволити')+'</button></div>'
 const buttons=card.querySelectorAll('button')
 function show(){
  card.hidden=false
  for(const button of buttons)button.setAttribute('aria-pressed',String(button.value===choice))
  if(blocked){
   card.querySelector('p').textContent=text('Analytics is off because of your browser privacy settings.','Аналітику вимкнено відповідно до налаштувань браузера.')
   buttons[1].hidden=true
   buttons[0].textContent=text('Close','Закрити')
  }
 }
 function close(){
  card.hidden=true
  if(settings.getBoundingClientRect().top<innerHeight&&settings.getBoundingClientRect().bottom>0)settings.focus({preventScroll:true})
 }
 settings.onclick=()=>{show();buttons[0].focus({preventScroll:true})}
 card.onkeydown=e=>{if(e.key==='Escape')close()}
 for(const button of buttons)button.onclick=()=>{
  close()
  choice=button.value
  try{localStorage.setItem(key,choice)}catch{}
  if(choice==='yes')start()
  else deny()
 }
 card.hidden=true
 document.body.append(card)
 if(!choice&&!blocked&&!privacy)show()
 if(blocked||choice==='no')deny()
 else start()
 function sync(){
  if(read()===choice)return
  choice=read()
  card.hidden=true
  if(choice==='yes')start()
  else deny()
 }
 addEventListener('storage',e=>{if(e.key===key||e.key===null)sync()})
 addEventListener('pageshow',e=>{if(e.persisted)sync()})
})()
const $=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
const paths={
dribbble:"M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M7 3.4Q14 11 16.4 21M2.4 10Q13 11 18.5 4.7M5 19Q10 10 21.8 13",
menu:'M4 7h16M4 12h16M4 17h16',
panel:'M5 3.5h14q2 0 2 2v13q0 2-2 2H5q-2 0-2-2v-13q0-2 2-2M9 4v16',
home:'M3 10 12 3l9 7v9a2 2 0 0 1-2 2h-4v-7H9v7H5a2 2 0 0 1-2-2Z',
work:'M4 7h16q2 0 2 2v9q0 2-2 2H4q-2 0-2-2V9q0-2 2-2M8 7V5q0-2 2-2h4q2 0 2 2v2M2 12q10 3 20 0M12 12v3',
user:'M16 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0M4 21q0-7 8-7t8 7Z',
mail:'M4 4.5h16q2 0 2 2v11q0 2-2 2H4q-2 0-2-2v-11q0-2 2-2ZM3 6l9 7 9-7',
box:'M12 2 3 7v10l9 5 9-5V7ZM3 7l9 5 9-5M12 12v10M7.5 4.5l9 5',
course:'M1 9l11-6 11 6-11 6ZM5 12v5q7 6 14 0v-5M22 10v7',
pen:'M4 16 17 3q1-1 2 0l2 2q1 1 0 2L8 20l-5 1ZM14 6l4 4M14 20h7',
in:'M5 9v11M5 4v.5M10 9v11m0-6c0-6 9-7 9 0v6',
tg:'M2 11 22 3l-4 18-7-5-4 3v-6ZM7 13l9-5-5 8',
git:'M9 22v-4c-4 1-4-2-6-3M15 22v-4c0-1-.3-1.6-1-2 4-.5 7-2 7-7 0-1.6-.6-3-1.6-4 .2-1 .2-2-.2-3-2 0-3 .8-4 1.5a15 15 0 0 0-6.4 0C8 3 6.5 2 5 2a6 6 0 0 0-.3 3A6 6 0 0 0 3 9c0 5 3 6.5 7 7-.6.5-1 1-1 2',
x:'M3 3h5l13 18h-5ZM3 21l7-8M14 10l6-7',
shape:'M11 3a8 8 0 1 0 0 16 8 8 0 0 0 0-16M12 12h9v9h-9z',
moon:'M20 15A9 9 0 0 1 9 4a9 9 0 1 0 11 11Z',
sun:'M17 12a5 5 0 1 0-10 0 5 5 0 1 0 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4',
copy:'M9 8h10q2 0 2 2v9q0 2-2 2H9q-2 0-2-2v-9q0-2 2-2M3 16V5q0-2 2-2h10',
map:'M12 22S4 14 4 10a8 8 0 1 1 16 0c0 4-8 12-8 12ZM15 10a3 3 0 1 0-6 0 3 3 0 1 0 6 0',
layers:'M2 7l10-5 10 5-10 5ZM2 12l10 5 10-5M2 17l10 5 10-5',
left:'M15 5l-7 7 7 7',right:'M9 5l7 7-7 7',close:'M5 5l14 14M19 5 5 19',
folder:'M2 6q0-2 2-2h5l3 3h8q2 0 2 2v9q0 2-2 2H4q-2 0-2-2Z'
};
const icon=k=>'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="'+(k==='in'?3:1.7)+'" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[k]+'"/></svg>';
all('[data-icon]').forEach(el=>el.insertAdjacentHTML('afterbegin',icon(el.dataset.icon)));
const root=document.documentElement;
// A cached page skips theme initialization. Keep a change made in the
// library sidebar when returning to the portfolio (and vice versa).
addEventListener('pageshow',e=>{
 if(!e.persisted)return
 try{
   const choice=localStorage.getItem('v3-theme')
   if(choice==='dark'||choice==='light')theme(choice==='dark')
 }catch{}
})
// The menu is also shared by older case studies loaded at runtime.
;(() => {
 const menu=document.querySelector('#navlinks')
 if(!menu)return
 const uk=root.lang==='uk'
 let link=menu.querySelector('[data-library-link]')
 if(!link){
  link=document.createElement('a')
  link.dataset.libraryLink=''
  link.href=uk?'/resources/uk.html':'/resources/'
  link.append(document.createElement('span'))
  link.firstChild.textContent=uk?'Ресурси':'Resources'
  menu.insertBefore(link,menu.querySelector('.nav-cta,.mobile-lang'))
 }
 const bar=menu.closest('.island')
 if(!bar)return
 const key='shain.library.entry',returnKey='shain.library.return'
 const motion=()=>bar.animate&&!matchMedia('(prefers-reduced-motion: reduce)').matches
 let flight,ghost,timer
 function cleanup(){
   clearTimeout(timer)
   flight?.cancel();flight=null
   ghost?.remove();ghost=null
   bar.style.removeProperty('visibility')
 }
 // Animate on the portfolio side in both directions. The real menu determines
 // the end geometry, even for direct library visits and a restored scroll position.
 function morph(origin){
   const returning=!!origin
   const box=bar.getBoundingClientRect()
   const small=matchMedia('(max-width:760px)').matches
   const button=origin||{left:small?16:22,top:small?16:22,width:small?152:Math.min(276,Math.max(244,innerWidth*.18)),height:small?42:52,uk,dark:root.classList.contains('dark')}
   ghost=document.createElement('div')
   ghost.ariaHidden='true'
   ghost.style.cssText='position:fixed;z-index:200;pointer-events:none;overflow:hidden;border-radius:60px;background:var(--nav,#191a1f);box-shadow:0 6px 20px #0002;color:white'
   const copy=bar.cloneNode(true)
   copy.inert=true
   const toggle=copy.querySelector('#expand')
   if(toggle)toggle.style.display=getComputedStyle(bar.querySelector('#expand')).display
   copy.querySelectorAll('[id]').forEach(x=>x.removeAttribute('id'))
   copy.style.cssText='position:absolute;top:50%;left:50%;box-shadow:none;transform:translate(-50%,-50%);width:'+box.width+'px;max-width:none;visibility:visible'
   const arrow=document.createElement('div')
   arrow.style.cssText='position:absolute;inset:0;display:flex;align-items:center;justify-content:center;white-space:nowrap;gap:'+(small?7:10)+'px;font-size:'+(small?13:14)+'px;font-weight:550;letter-spacing:-.02em'
   arrow.innerHTML='<svg style="width:'+(small?17:20)+'px;height:auto" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12H4m7-7-7 7 7 7"/></svg>'+(button.uk?'На сайт автора':'Back to site')
   ghost.append(copy,arrow);document.body.append(ghost)
   bar.style.visibility='hidden'
   const frames=(a,b)=>returning?[b,a]:[a,b]
   copy.animate(frames({opacity:1},{opacity:0}),{duration:165,delay:returning?220:0,fill:'both'})
   arrow.animate(frames({opacity:0,transform:'translateX(10px)'},{opacity:1,transform:'none'}),{duration:165,delay:returning?0:220,fill:'both'})
   const rect=({left,top,width,height},backgroundColor)=>({left:left+'px',top:top+'px',width:width+'px',height:height+'px',backgroundColor})
   flight=ghost.animate(frames(rect(box,getComputedStyle(bar).backgroundColor),rect(button,button.dark?'#32333a':'#191a1f')),
      {duration:410,easing:'cubic-bezier(.58,.04,.16,1)',fill:'both'})
   flight.onfinish=()=>{
     if(returning){cleanup();return}
     location.assign(link.href)
     timer=setTimeout(cleanup,2500)
   }
 }
 function restore(){
   let origin
   try{
     origin=JSON.parse(sessionStorage.getItem(returnKey))
     sessionStorage.removeItem(returnKey)
     sessionStorage.removeItem(key)
   }catch{return}
   if(!origin||origin.to!==location.pathname||!motion()||!Number.isFinite(origin.time)||Math.abs(Date.now()-origin.time)>15000)return
   if(![origin.left,origin.top,origin.width,origin.height].every(v=>Number.isFinite(v)&&v>0&&v<=innerWidth))return
   morph(origin)
 }
 // A fresh document can start before slow images load. A cached page skips
 // the script entirely, so consume its one-shot return only on pageshow.
 queueMicrotask(restore)
 addEventListener('pagehide',cleanup)
 addEventListener('pageshow',e=>{
   if(e.persisted)restore()
 })
 link.addEventListener('click',e=>{
   if(e.button!==0||e.ctrlKey||e.altKey||e.shiftKey||e.metaKey||e.defaultPrevented)return
   try{sessionStorage.setItem(key,JSON.stringify({from:location.href,time:Date.now(),to:link.pathname}))}catch{}
   if(!motion())return
   e.preventDefault()
   if(!ghost)morph()
 })
})()
const themeButton = $('#theme')
const island = $('.island')
const inLibrary = document.body.hasAttribute('data-library')
const arcEnabled = island && themeButton && document.querySelector('link[href*="third.css"]')
const footerMode=matchMedia('(max-width:900px)')
const reducedThemeMotion=matchMedia('(prefers-reduced-motion: reduce)')
// Local comparison only. Both previews use the same dial and interaction code.
const waveEnabled=typeof document.startViewTransition==='function' &&
  !(['127.0.0.1','localhost'].includes(location.hostname) && new URLSearchParams(location.search).get('wave')==='off')
let pendingTheme,themeDelay=0,themeWave=null
function stopWave(){
 if(pendingTheme){
   const {timer,apply}=pendingTheme
   pendingTheme=null
   clearTimeout(timer)
   apply()
 }
 themeWave?.skipTransition()
}
function revealTheme(apply){
 if(!waveEnabled || document.hidden || reducedThemeMotion.matches){
   apply()
   return
 }
 const rect=(themeButton.querySelector('.knob')||themeButton).getBoundingClientRect()
 const x=rect.left+rect.width/2, y=rect.top+rect.height/2
 const width=innerWidth,height=innerHeight
 const radius=Math.ceil(Math.hypot(Math.max(x,width-x),Math.max(y,height-y)))
 if(!rect.width || y<0 || y>height || x<0 || x>width){apply();return}
 // Only capture the viewport after release. Never duplicate the page or intercept input.
 let transition
 try{
   transition=document.startViewTransition(()=>{
     if(themeWave===transition){
       root.style.setProperty('--wave-center',Math.round(x)+'px '+Math.round(y)+'px')
       root.style.setProperty('--wave-radius',radius+1+'px')
       root.classList.add('theme-wave')
     }
     apply()
   })
 }catch{apply();return}
 themeWave=transition
 const resized=()=>{
   if(innerWidth!==width || innerHeight!==height)transition.skipTransition()
 }
 window.addEventListener('resize',resized)
 // Skipping a transition still runs its DOM update.
 transition.ready.catch(()=>{})
 const cleanup=()=>{
   window.removeEventListener('resize',resized)
   if(themeWave!==transition)return
   themeWave=null
   root.classList.remove('theme-wave')
   root.style.removeProperty('--wave-center')
   root.style.removeProperty('--wave-radius')
 }
 transition.finished.then(cleanup,cleanup)
}
// Prepare the short Air cues on interaction. Never play on initial theme restore.
const airBase = new URL('media/flow-air/', document.currentScript?.src || location.origin + '/')
const airEnabled = new URLSearchParams(location.search).get('sound') !== 'off'
let airBank,airLast
function prepareAir(){
 if(!airEnabled || airBank || typeof Audio !== 'function')return
 try{
   airBank = ['light','dark'].map(mode=>{
     const clip=new Audio(new URL(mode+'.mp3',airBase).href)
     clip.preload='auto'
     return clip
   })
 }catch{}
}
function playAir(dark){
 if(!airEnabled||document.hidden)return
 prepareAir()
 if(!airBank)return
 try{
   airLast?.pause()
   airLast=airBank[Number(dark)]
   airLast.currentTime=0
   airLast.play()?.catch(()=>{})
 }catch{}
}
if(airEnabled){
 for(const type of ['pointerenter','focus','pointerdown'])themeButton.addEventListener(type,prepareAir,{once:true,passive:true})
}
const themeDrags = new WeakSet()
function theme(dark,animate=false,source='footer') {
 clearTimeout(pendingTheme?.timer)
 pendingTheme=null
 stopWave()
 const apply=()=>{
   if(animate && arcEnabled && (themeButton.getAttribute('aria-checked')==='true')!==dark)return
   const changed = root.classList.contains('dark') !== dark
   if(animate)root.classList.add('recolor')
   root.classList.toggle('dark',dark)
   if(animate)requestAnimationFrame(()=>requestAnimationFrame(()=>root.classList.remove('recolor')))
   if(animate && changed){
     playAir(dark)
     metric('set','theme_actual',dark?'dark':'light')
     metric('event',dark?'theme_dark':'theme_light')
     // Use distinct visitors for the corner, without adding the drag count twice.
     if(inLibrary) metric('event','theme_switch_sidebar')
     else if(source === 'footer') metric('event','theme_switch_footer')
     else {
       metric('event','theme_switch_corner')
       if(source === 'drag') metric('event','theme_switch_drag')
     }
   }
 }
 // Let the thumb reach the compositor before repainting the page.
 if (!arcEnabled) {
   const change=()=>{
     apply()
     themeButton.innerHTML=icon(dark?'sun':'moon')
     themeButton.setAttribute('aria-pressed',String(dark))
     themeButton.title = root.lang==='uk' ? (dark?'Увімкнути світлу тему':'Увімкнути темну тему') :
        (dark?'Switch to light mode':'Switch to dark mode')
   }
   if(inLibrary && animate)revealTheme(change)
   else change()
   return
 }
 themeButton.setAttribute('aria-checked',String(dark))
 themeButton.title = root.lang==='uk' ? (dark?'Увімкнути світлу тему':'Увімкнути темну тему') :
    (dark?'Switch to light mode':'Switch to dark mode')
 if(!animate || reducedThemeMotion.matches || root.classList.contains('dark')===dark)apply()
 else if(footerMode.matches)revealTheme(apply)
 else {
   const timer=setTimeout(()=>{
     pendingTheme=null
     revealTheme(apply)
   },themeDelay)
   pendingTheme={timer,apply}
 }
}
if (arcEnabled) {
 window.addEventListener('scroll',stopWave,{passive:true})
 reducedThemeMotion.addEventListener('change',stopWave)
 // Keep a single focusable control and put it back in its original footer slot on phones.
 const footerSlot=document.createComment('theme')
 themeButton.before(footerSlot)
 function placeTheme(){
   themeButton.className=footerMode.matches?'icon theme-footer':'theme-arc'
   if(footerMode.matches)footerSlot.after(themeButton)
   else island.after(themeButton)
 }
 placeTheme()
 footerMode.addEventListener('change',placeTheme)
 themeButton.setAttribute('role','switch')
 themeButton.setAttribute('aria-label',root.lang==='uk'?'Темна тема':'Dark mode')
 // The rail, markers and thumb use the same path in a 90-unit square.
 const size=90, center=20, span=size-2*center, radius=24
 const run=span-radius, bend=radius*Math.PI/2, travelLength=2*run+bend
 const path='M'+center+' '+center+' h'+run+' a'+radius+' '+radius+' 0 0 1 '+radius+' '+radius+' v'+run
 themeButton.style.setProperty('--thumb-size',2*center/size*100+'%')
 themeButton.style.setProperty('--travel',span/size*100+'%')
 function along(t){
   const d=t*travelLength
   if(d<=run)return [d,0]
   if(d>=run+bend)return [span,span-(travelLength-d)]
   const a=(d-run)/radius
   return [run+radius*Math.sin(a),radius*(1-Math.cos(a))]
 }
 const markers=Array.from({length:6},(_,i)=>{
   const [x,y]=along((i+1)/7)
   return '<circle cx="'+(center+x)+'" cy="'+(center+y)+'" r="1.45"/>'
 }).join('')
 const dots = Array.from({length:24},(_,i)=>{
   const a=i*2.39996,r=2+8*Math.sqrt(i/24)
   return '<circle cx="'+(12+r*Math.cos(a))+'" cy="'+(12+r*Math.sin(a))+'" r=".85"/>'
 }).join('')
 themeButton.innerHTML='<svg class="rail" viewBox="0 0 '+size+' '+size+'" aria-hidden="true">'+
   '<path d="'+path+'"/>'+
   '<g>'+markers+'</g></svg>'+
   '<span class="pivot" aria-hidden="true"><span class="knob"><span class="symbol">'+icon('sun')+icon('moon')+'</span><svg class="dust" viewBox="0 0 24 24">'+dots+'</svg></span></span>'
 const pivot=themeButton.querySelector('.pivot'), knob=themeButton.querySelector('.knob')
 const symbol=knob.querySelector('.symbol'), dust=knob.querySelector('.dust')
 const reduce=reducedThemeMotion
 let accents=[]
 let gesture=null, flight=null, from=null, blockClick=false
 const side=()=>Number(themeButton.getAttribute('aria-checked')==='true')
 const clamp=t=>Math.max(0,Math.min(1,t))
 function position(t){
   const [x,y]=along(t)
   return 'translate3d('+(100*x/size)+'%,'+(100*y/size)+'%,0)'
 }
 function settle(start,end,changed){
   flight?.cancel()
   pivot.style.removeProperty('transform')
   for(const anim of accents)anim.cancel()
   accents=[]
   if(reduce.matches || !pivot.animate)return
   const distance=Math.abs(end-start)
   const travel=distance*310
   const duration=travel+310
   // Capture at the first compression, when the slider is almost stationary.
   themeDelay=waveEnabled ? Math.max(130,travel) : Math.max(68,travel-25)
   const frames=[]
   for(let i=0;i<64 && distance>.001;i++){
     const t=i/64, eased=t*t*(2.45-1.45*t)
     frames.push({offset:t*travel/duration,transform:position(start+(end-start)*eased)})
   }
   const sign=end?1:-1
   for(const [ms,rebound] of [[0,0],[86,.051],[174,0],[235,.009],[310,0]]){
     frames.push({offset:(travel+ms)/duration,transform:position(end-sign*rebound),easing:'ease-in-out'})
   }
   flight=pivot.animate(frames,{duration})
   const squash=end?'scale(1.13,.85)':'scale(.85,1.13)'
   const stretch=end?'scale(.94,1.07)':'scale(1.07,.94)'
   accents.push(knob.animate([{transform:'scale(1)'},{transform:stretch,offset:.21},
     {transform:squash,offset:.37},{transform:stretch,offset:.61},
     {transform:'scale(1.025,.98)',offset:.8},{transform:'scale(1)'}],
     {delay:Math.max(0,travel-125),duration:380,easing:'linear'}))
   if(!changed)return
   accents.push(symbol.animate([{opacity:0,transform:'scale(.42)'},{opacity:0,offset:.3},{opacity:1,transform:'scale(1)'}],{duration:distance*150+175}))
   accents.push(dust.animate([{opacity:0,transform:'rotate(-45deg) scale(.5)'},{opacity:.9,transform:'rotate(0) scale(1.1)',offset:.42},
     {opacity:0,transform:'rotate(65deg) scale(.45)'}],{duration:distance*140+200}))
 }
 function progress(e){
   const g=gesture
   // Invert x + y, which increases monotonically along the turn.
   // Preserve the grab offset even when pressing near the rim.
   const sum=2*span*g.start+(e.clientX-g.x+e.clientY-g.y)*size/g.width
   if(sum<=run)return clamp(sum/travelLength)
   if(sum>=span+radius)return clamp(1-(2*span-sum)/travelLength)
   const angle=Math.PI/4+Math.asin((sum-span)/(radius*Math.SQRT2))
   return (run+radius*angle)/travelLength
 }
 themeButton.addEventListener('pointerdown',e=>{
   if(footerMode.matches || !e.isPrimary || e.button!==0)return
   themeWave?.skipTransition()
   blockClick=false;from=null
   const b=themeButton.getBoundingClientRect()
   gesture={x:e.clientX,y:e.clientY,width:b.width,start:side(),id:e.pointerId,dragged:false}
   themeButton.setPointerCapture(e.pointerId)
 })
 themeButton.addEventListener('pointermove',e=>{
   if(footerMode.matches)return
   // Do not update the hero portrait or measure its layout while using the switch.
   e.stopPropagation()
   if(!gesture || gesture.id!==e.pointerId)return
   if(!gesture.dragged){
     if(Math.hypot(e.clientX-gesture.x,e.clientY-gesture.y)<5)return
     stopWave()
     gesture.dragged=true
     flight?.cancel()
   }
   pivot.style.transform=position(progress(e))
 })
 function finish(e){
   if(!gesture || gesture.id!==e.pointerId)return
   if(gesture.dragged){
     const t=progress(e)
     blockClick=e.type!=='pointerup'||Number(t>=.5)===side()
     if(blockClick)settle(t,side(),false)
     else from=t
   }
   gesture=null
 }
 for(const type of ['pointerup','pointercancel','lostpointercapture'])themeButton.addEventListener(type,finish)
 themeButton.addEventListener('click',e=>{
   if(footerMode.matches)return
   if(blockClick && e.detail){blockClick=false;e.stopImmediatePropagation();return}
   if(from !== null && e.detail)themeDrags.add(e)
   const start=from??side()
   from=null;blockClick=false
   settle(start,1-side(),true)
 },true)
}
let assigned
try{
 const choice=localStorage.getItem('v3-theme')
 if(root.dataset.experiment==='theme-v1' && window.portfolioAnalyticsConsent===true && typeof window.clarity==='function'){
  assigned=localStorage.getItem('theme-v1')
  if(!assigned&&!choice){
   assigned=Math.random()<.5?'light':'dark'
   localStorage.setItem('theme-v1',assigned)
  }
  if(assigned)window.clarity('set','theme_variant',assigned)
 }
 theme((choice||assigned)==='dark')
}catch{theme(false)}
$('#theme').onclick=e=>{
 const dark=arcEnabled?themeButton.getAttribute('aria-checked')!=='true':themeButton.getAttribute('aria-pressed')!=='true'
 const source=!arcEnabled || footerMode.matches ? 'footer' : themeDrags.has(e) ? 'drag' : 'corner'
 theme(dark,true,source)
 try{localStorage.setItem('v3-theme',dark?'dark':'light')}catch{}
}
if(!inLibrary){
function toggle(force){
 const open=typeof force==='boolean'?force:!root.classList.contains('open');
 root.classList.toggle('open',open);$('#expand').setAttribute('aria-expanded',String(open));
 $('#expand').innerHTML=icon(open?'close':'menu');
}
$('#expand').onclick=()=>toggle();
$('nav').addEventListener('click',e=>{if(e.target.closest('a'))toggle(false)});
document.addEventListener('pointerdown',e=>{if(root.classList.contains('open')&&!e.target.closest('.island'))toggle(false)});
const sections=all('.column section[id]'),links=all('nav a[href^="#"]');
function update(){
 root.classList.toggle('scrolled',scrollY>90);
 const atEnd=scrollY>0 && scrollY+innerHeight>=root.scrollHeight-4
 const active=sections.filter(s=>s.getBoundingClientRect().top<=Math.min(180,innerHeight*.28)).pop()
 const id=atEnd?'#contacts':active?'#'+active.id:'#home'
 for(const a of links){a.classList.toggle('active',a.hash===id);if(a.hash===id)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current')}
}
addEventListener('scroll',update,{passive:true});addEventListener('hashchange',update);addEventListener('resize',update);addEventListener('load',update);
const language=$('.language')
document.addEventListener('click',e=>{if(!language.contains(e.target))language.open=false})
language.addEventListener('toggle',()=>{if(language.open)toggle(false)})
$('#expand').addEventListener('click',()=>language.open=false)
addEventListener('keydown',e=>{if(e.key==='Escape')language.open=false})
all('.language a,.mobile-lang a').forEach(a=>a.addEventListener('click',()=>{a.hash=location.hash}))
update();
}

try{localStorage.setItem('shain.lang',root.lang)}catch{}
function metric(type,name,...rest){
 if(!window.portfolioAnalyticsConsent)return
 window.clarity?.(type,name,...rest)
 if(type==='event')window.gtag?.('event',name,{theme_actual:document.documentElement.classList.contains('dark')?'dark':'light'})
}
metric('set','language',root.lang)
$('.cv')?.addEventListener('click',()=>metric('event','cv_click'))

all('.language a,.mobile-lang a').forEach(a=>a.addEventListener('click',()=>{
 if(a.hreflang!==root.lang)metric('event','language_'+a.hreflang)
}))
