(()=>{
 const ua=document.documentElement.lang==='uk'
 const dialog=document.querySelector('#fortune-contact')
 document.querySelector('#predict').onclick=e=>{
  e.preventDefault()
  dialog.showModal()
  metric('event','prediction_contact')
 }
 dialog.onclick=e=>{
  if(e.target!==dialog)return
  const b=dialog.getBoundingClientRect()
  if(e.clientX<b.left||e.clientX>b.right||e.clientY<b.top||e.clientY>b.bottom)dialog.close()
 }
 const label=ua?'Варіанти дизайну':'Design options'
 const trigger=document.createElement('button')
 trigger.id='tune'
 trigger.setAttribute('aria-label',label)
 trigger.title=label
 trigger.setAttribute('popovertarget','hero-options')
 trigger.innerHTML='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"><path d="M10 2h4l.65 2.45 1.8.8 2.25-1.2 2.8 2.83-1.2 2.2.7 1.75 2 .55v3.24l-2.27.61-.8 1.74 1.04 2.04-2.84 2.68-2.14-1.22-1.65.65L13.8 23h-3.6l-.6-2.04-1.8-.76-2.1 1.12-2.75-2.8 1.14-2.13-.8-1.8L1 14v-3.5l2.26-.6.7-1.74-1.14-2.1 2.86-2.7 2.1 1.2 1.64-.6Z"/><circle cx="12" cy="12" r="3.6"/></svg>'
 const panel=document.createElement('div')
 panel.id='hero-options'
 panel.setAttribute('popover','auto')
 const root=document.documentElement
 const experiments=['localhost','127.0.0.1','[::1]'].includes(location.hostname) && new URLSearchParams(location.search).has('lab')
 if(experiments)document.body.append(trigger,panel)
 const modeKey='shain.lab.back'
 let mode='joke'
 try{if(experiments&&localStorage.getItem(modeKey)==='foil')mode='foil'}catch{}
 root.dataset.back=mode
 paper.addEventListener('animationend',e=>{if(e.animationName==='arrival')paper.classList.remove('arriving')})
 if(reduced.matches)paper.classList.remove('arriving')
 const backs=document.createElement('fieldset')
 backs.className='backs'
 backs.innerHTML='<legend>'+(ua?'Зворот фото':'Photo back')+'</legend>'
 panel.append(backs)
 for(const [id,title] of [['joke',ua?'Чорний глянець':'Glossy black'],['foil',ua?'Голографічна картка':'Reflective ID']]){
  const label=document.createElement('label')
  label.innerHTML='<input name="back" type="radio" value="'+id+'"><span>'+title+'</span>'
  const input=label.firstChild
  input.checked=id===mode
  input.onclick=()=>{
   root.dataset.back=id
   try{localStorage.setItem(modeKey,id)}catch{}
   if(scrollY>100)window.scrollTo({top:0,behavior:reduced.matches?'instant':'smooth'})
   if(printCard.getAttribute('aria-pressed')!=='true')flip({preview:true})
  }
  backs.append(label)
 }
 panel.addEventListener('toggle',event=>{
  if(event.newState==='closed'&&printCard.getAttribute('aria-pressed')==='true'){
   if(turning)Promise.allSettled(paper.getAnimations().map(anim=>anim.finished)).then(()=>{if(!panel.matches(':popover-open')&&printCard.getAttribute('aria-pressed')==='true')flip({preview:true})})
   else flip({preview:true})
  }
 })
 document.addEventListener('pointermove',e=>{
  if(reduced.matches||printCard.getAttribute('aria-pressed')!=='true'||root.dataset.back!=='foil')return
  const box=printCard.getBoundingClientRect()
  const u=Math.tanh((e.clientX-box.x-box.width/2)/box.width)
  const v=Math.tanh((e.clientY-box.y-box.height/2)/box.height)
  for(const [k,n] of Object.entries({fx:50+50*u,fy:50+50*v,shine:30*u,rise:15*v}))paper.style.setProperty('--'+k,n+'%')
 },{passive:true})
 // Cut the badge area out of the image itself, including both concave joins.
 const badge=printCard.querySelector('.available')
 const notch=()=>{
  const w=face.offsetWidth,h=face.offsetHeight,x=w-badge.offsetWidth-1,y=h-badge.offsetHeight-1
  const r=Math.min(12,badge.offsetHeight*.43)
  if(w&&h)face.style.clipPath="path('M0 0 H"+w+' V'+(y-r)+' q0 '+r+' '+(-r)+' '+r+' H'+(x+r)+' q'+(-r)+' 0 '+(-r)+' '+r+' V'+(h-r)+' q0 '+r+' '+(-r)+' '+r+" H0 Z')"
 }
 const observer=new ResizeObserver(notch)
 observer.observe(face);observer.observe(badge);notch()
})()
