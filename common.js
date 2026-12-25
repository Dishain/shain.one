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
  const kind=end?'case':document.querySelector('.post,.journal')?'blog':document.querySelector('#home')?'home':'other'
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
 const policy=(location.pathname.startsWith('/blog/')?'../':'')+(ua?'privacy-uk.html':'privacy.html')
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
function theme(dark){
 root.classList.toggle('dark',dark);$('#theme').innerHTML=icon(dark?'sun':'moon');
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
$('#theme').onclick=()=>{
 theme(!root.classList.contains('dark'))
 try{localStorage.setItem('v3-theme',root.classList.contains('dark')?'dark':'light')}catch{}
}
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

try{localStorage.setItem('shain.lang',root.lang)}catch{}
function metric(type,name,...rest){
 if(!window.portfolioAnalyticsConsent)return
 window.clarity?.(type,name,...rest)
 if(type==='event')window.gtag?.('event',name,{theme_actual:document.documentElement.classList.contains('dark')?'dark':'light'})
}
metric('set','language',root.lang)
$('.cv').addEventListener('click',()=>metric('event','cv_click'))
$('#theme').addEventListener('click',()=>metric('event',root.classList.contains('dark')?'theme_dark':'theme_light'))
all('.language a,.mobile-lang a').forEach(a=>a.addEventListener('click',()=>{
 if(a.hreflang!==root.lang)metric('event','language_'+a.hreflang)
}))
