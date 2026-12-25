(()=>{
 const ua=root.lang==='uk'
 const actual=()=>root.classList.contains('dark')?'dark':'light'
 const measure=(action,element)=>{
  if(action!=='contact_dribbble'){
   metric('event','contact_intent')
   if(element.closest('.proposal'))metric('event',element.closest('.story')?'case_end_contact':'home_hire_contact')
  }
  metric('event',action)
  metric('event',action+'_'+actual())
 }
 metric('set','theme_actual',actual())
 if(assigned)metric('event','theme_exposure')
 $('#theme').addEventListener('click',()=>metric('set','theme_actual',actual()))
 for(const btn of all('.address')){
  btn.onclick=async()=>{
   let ok=false
   const value='web.shain@gmail.com'
   try{await navigator.clipboard.writeText(value);ok=true}
   catch{
    const range=document.createRange(),selection=getSelection()
    range.selectNodeContents(btn.querySelector('span'))
    selection.removeAllRanges();selection.addRange(range)
    try{ok=document.execCommand('copy')}catch{}
    if(ok)selection.removeAllRanges()
   }
   if(ok)measure('contact_email_copy',btn)
   btn.querySelector('output').textContent=ok?(ua?'Скопійовано':'Copied'):(ua?'Скопіюйте вручну':'Copy manually')
   clearTimeout(btn.timer)
   btn.timer=setTimeout(()=>btn.querySelector('output').textContent='',1900)
  }
 }
 for(const a of all('[data-contact]'))a.addEventListener('click',()=>measure('contact_'+a.dataset.contact,a))
 const up=$('.up')
 function scrollButton(){up.hidden=scrollY<Math.max(500,innerHeight*.8)}
 addEventListener('scroll',scrollButton,{passive:true});scrollButton()
 up.onclick=()=>window.scrollTo({top:0,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'})
 const compare=$('.frames input')
 if(compare)compare.oninput=()=>compare.parentElement.style.setProperty('--pos',compare.value+'%')
 const observer=new IntersectionObserver(items=>items.forEach(item=>{
   if(item.isIntersecting && item.intersectionRatio>=.35){item.target.classList.add('seen');observer.unobserve(item.target)}
 }),{threshold:.35})
 all('.autograph,.sculpt').forEach(el=>observer.observe(el))
 const preview=document.createElement('img')
 preview.className='shot';preview.alt='';preview.hidden=true;document.body.append(preview)
 const hide=()=>preview.hidden=true
 addEventListener('scroll',hide,{passive:true})
 addEventListener('keydown',e=>{if(e.key==='Escape')hide()})
 for(const card of all('[data-shot]')){
   card.onpointermove=e=>{
    if(e.pointerType!=='mouse'||innerWidth<900||e.target.closest('a'))return hide()
    if(preview.getAttribute('src')!==card.dataset.shot)preview.src=card.dataset.shot
    preview.hidden=false
    const width=preview.offsetWidth, height=preview.offsetHeight||220
    const left=e.clientX+width+28<innerWidth?e.clientX+20:Math.max(10,e.clientX-width-20)
    preview.style.translate=left+'px '+Math.max(12,Math.min(innerHeight-height-16,e.clientY-45))+'px'
   }
   card.onpointerleave=hide
 }
})()
;(()=>{
 const map=document.querySelector('.network')
 if(!map)return
 const svg=map.querySelector('svg'),hub=map.querySelector('.nexoball')
 const lines=[...map.querySelectorAll('.node:not(.nexoball)')].map((node,i)=>
  ['aura','base','core','spark','spark ember'].map((cls,n)=>{
   const path=document.createElementNS(svg.namespaceURI,'path')
   path.setAttribute('class',cls)
   path.setAttribute('pathLength','100')
   path.style.animationDelay=(-i*1.23+(n===4?.14:0))+'s'
   svg.append(path)
   return path
  }))
 new ResizeObserver(()=>{
  const w=map.clientWidth,h=map.clientHeight,rx=hub.offsetWidth/2,ry=hub.offsetHeight/2
  svg.setAttribute('viewBox',[0,0,w,h].join(' '))
  map.querySelectorAll('.node:not(.nexoball)').forEach((el,i)=>{
   const sx=el.offsetLeft,sy=el.offsetTop
   let d
   if(i===4){
    const x=w/2-rx+4,y=h/2
    d=['M',sx+el.offsetWidth/2,y,'H',x].join(' ')
   }else{
    const j=i<2?1:-1,k=i%2===0?-1:1
    const a=sy+j*el.offsetHeight/2,x=w/2+k*rx*.43
    const y=h/2-j*(ry*.785-6),mid=(a+y)/2
    d=['M',sx,a,'C',sx,mid,x,mid,x,y-j*13,'V',y].join(' ')
   }
   for(const p of lines[i])p.setAttribute('d',d)
  })
 }).observe(map)
})()
;(()=>{
 const copy=document.querySelector('[data-copy-prompt]')
 if(!copy)return
 const code=document.querySelector('#agent-prompt'),status=document.querySelector('[data-copy-status]')
 copy.onclick=async()=>{
  try{
   await navigator.clipboard.writeText(code.textContent)
   status.textContent=root.lang==='uk'?'Промпт скопійовано':'Prompt copied'
  }catch{
   const r=document.createRange()
   r.selectNodeContents(code);getSelection().removeAllRanges();getSelection().addRange(r)
   status.textContent=root.lang==='uk'?'Виділено для копіювання':'Selected for copying'
  }
 }
})()

for(const link of all('.reading .telegram-button'))link.addEventListener('click',()=>{
 metric('event','blog_telegram_click')
 metric('event',link.closest('.rail')?'blog_telegram_rail':'blog_telegram_end')
})
const lastInvite = document.querySelector('.reading .end-invite')
const channelRail = document.querySelector('.reading .rail')
if (lastInvite && channelRail && 'IntersectionObserver' in window) {
  new IntersectionObserver(([entry]) => {
    channelRail.classList.toggle('out-of-view', entry.isIntersecting && !channelRail.matches(':focus-within'))
  }).observe(lastInvite)
}

;(()=>{
 const list=document.getElementById('press-list')
 if(!list)return
 const nav=document.querySelector('#highlights .press-nav')
 const [prev,next]=nav.querySelectorAll('button')
 const sync=()=>{
   prev.disabled=list.scrollLeft<2
   next.disabled=list.scrollLeft+list.clientWidth>=list.scrollWidth-2
 }
 const move=direction=>{
   const step=list.children[1].offsetLeft-list.children[0].offsetLeft
   list.scrollBy({left:step*direction,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth'})
 }
 prev.onclick=()=>move(-1)
 next.onclick=()=>move(1)
 list.addEventListener('scroll',sync,{passive:true})
 new ResizeObserver(sync).observe(list)
 nav.hidden=false
 sync()
})()
