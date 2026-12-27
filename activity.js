(()=>{
 const widget=document.querySelector('.github-year')
 if(!widget)return
 const uk=document.documentElement.lang==='uk'
 function calendar(days,uk){
 const locale=uk?'uk-UA':'en-US'
 const dateLabel=new Intl.DateTimeFormat(locale,{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'})
 const monthLabel=new Intl.DateTimeFormat(locale,{month:'short',timeZone:'UTC'})
 const start=Date.parse(days[0].date), offset=new Date(start).getUTCDay()
 const weeks=Math.ceil((days.length+offset)/7)
 const last=days.at(-1).date
 let total=0,months='',cells='',previous=-4
 days.forEach(({date,count,level},i)=>{
   const d=new Date(start+86400000*i)
   if(d.toISOString().slice(0,10)!==date||!Number.isSafeInteger(count)||count<0||![0,1,2,3,4].includes(level))throw Error('Invalid day')
   total+=count
   const x=Math.floor((offset+i)/7),y=(offset+i)%7
   if(d.getUTCDate()===1&&x-previous>=3&&weeks-x>=3){
    months+='<span style="grid-column:'+(x+1)+' / span 3">'+monthLabel.format(d).replace('.','')+'</span>'
    previous=x
   }
   cells+='<i class="c'+level+'" data-n="'+count+'"></i>'
 })
 const range=dateLabel.format(start)+' – '+dateLabel.format(Date.parse(last))
 const title=uk?'Активність на GitHub':'GitHub contributions'
 const desc=uk?'внесків за рік':'contributions in the last year'
 return `<div class="gh-heading"><strong>${title}</strong><a href="https://github.com/Dishain">@Dishain ↗</a></div>
 <div class="gh-scroll" tabindex="0" role="group" aria-label="${title} · ${range}" dir="rtl"><div class="gh-grid" dir="ltr" style="--weeks:${weeks};--offset:${offset+1}" data-start="${days[0].date}">
 <div class="gh-months">${months}</div><div class="gh-cells" aria-hidden="true">${cells}</div></div></div>
 <div class="gh-bottom"><div><b>${total.toLocaleString(locale)}</b> ${desc}</div><small>${range}</small></div>`
}
 const dates=new Intl.DateTimeFormat(uk?'uk-UA':'en-US',{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'})
 const tooltip=document.createElement('span')
 tooltip.className='gh-tip'
 tooltip.hidden=true
 widget.append(tooltip)
 function hide(){tooltip.hidden=true}
 function show(e){
  const cell=e.target.closest('[data-n]')
  if(!cell)return hide()
  const grid=cell.closest('.gh-grid')
  const day=Date.parse(grid.dataset.start)+Array.prototype.indexOf.call(cell.parentNode.children,cell)*86400000
  tooltip.textContent=dates.format(day)+' · '+cell.dataset.n
  tooltip.hidden=false
  const p=widget.getBoundingClientRect(),r=cell.getBoundingClientRect()
  tooltip.style.left=Math.max(0,Math.min(p.width-tooltip.offsetWidth,r.left-p.left+(r.width-tooltip.offsetWidth)/2))+'px'
  tooltip.style.top=r.top-p.top-tooltip.offsetHeight-7+'px'
 }
 widget.addEventListener('pointerover',show)
 widget.addEventListener('click',show)
 widget.addEventListener('pointerleave',hide)
 widget.addEventListener('scroll',hide,true)
 document.addEventListener('keydown',e=>{if(e.key==='Escape')hide()})
 let checked=0
 async function refresh(){
  if(document.hidden||Date.now()-checked<3600000)return
  checked=Date.now()
  try{
   const res=await fetch('https://github-contributions-api.jogruber.de/v4/Dishain?y=last',{credentials:'omit',referrerPolicy:'no-referrer',signal:AbortSignal.timeout(10000)})
   if(!res.ok)return
   const {contributions:days}=await res.json()
   if(!Array.isArray(days)||days.length<365||days.length>372||days.at(-1).date<widget.dataset.through)return
   const html=calendar(days,uk)
   if(widget.contains(document.activeElement)||widget.matches(':hover')){checked=0;return}
   widget.querySelector('.gh-body').innerHTML=html
   widget.dataset.through=days.at(-1).date
   widget.dataset.source='api'
  }catch{ /* The dated HTML calendar stays available offline. */ }
 }
 // Keep the static contribution calendar readable while the live data loads.
 function start(){
  refresh()
  setInterval(refresh,60000)
  document.addEventListener('visibilitychange',refresh)
 }
 if('IntersectionObserver' in window){
  const observer=new IntersectionObserver(([entry])=>{
   if(!entry.isIntersecting)return
   observer.disconnect()
   start()
  },{rootMargin:'800px 0px'})
  observer.observe(widget)
 }else start()
})()
