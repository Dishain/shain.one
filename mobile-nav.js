// The site navigation and the resource catalogue share one mobile presentation.
// Rebuild its links when opened so language, counters and the active page stay current.
export function mobileNavigation(trigger,breakpoint,library=false){
 const uk=root.lang==='uk'
 const dialog=document.createElement('dialog')
 dialog.className='mobile-sheet'
 dialog.id='mobile-navigation'
 const title=library?(uk?'Ресурси':'Resources'):(uk?'Меню':'Menu')
 dialog.setAttribute('aria-label',title)
 trigger.setAttribute('aria-label',title)
 trigger.setAttribute('aria-haspopup','dialog')
 trigger.setAttribute('aria-controls',dialog.id)
 trigger.innerHTML=icon('menu')
 dialog.innerHTML='<div class="sheet-panel" tabindex="-1" autofocus><div class="sheet-tools"><div class="sheet-langs"></div><button type="button" class="sheet-mode"></button></div><div class="sheet-list"></div></div><button type="button" class="sheet-close">'+icon('close')+(uk?'Закрити':'Close')+'</button>'
 document.body.append(dialog)
 const panel=dialog.querySelector('.sheet-panel')
 const languages=panel.querySelector('.sheet-langs')
 const list=panel.querySelector('.sheet-list')
 const mode=panel.querySelector('.sheet-mode')
 const hide=()=>{if(dialog.open)dialog.close();trigger.setAttribute('aria-expanded','false')}
 function setMode(){
   const dark=root.classList.contains('dark')
   mode.innerHTML=icon(dark?'sun':'moon')
   mode.setAttribute('aria-label',dark?(uk?'Світла тема':'Light theme'):(uk?'Темна тема':'Dark theme'))
 }
 mode.onclick=()=>themeButton.click()
 const watcher=new MutationObserver(setMode)
 function action(source,cls){
   const el=document.createElement(source.href?'a':'button')
   if(source.href)el.href=source.href
   else el.type='button'
   el.className=cls
   el.onclick=e=>{
     if(e.metaKey||e.ctrlKey||e.shiftKey||e.altKey||e.button!==0)return
     e.preventDefault()
     hide()
     source.click()
   }
   return el
 }
 function row(source){
   const cv=source.classList.contains('cv')
   const key=cv?'cv':source.hasAttribute('data-library-link')?'resources':source.hash?.slice(1)||'blog'
   const artwork={work:'shape',experience:'work',products:'box',blog:'pen',resources:'layers',contacts:'mail'}
   const item=action(source,'sheet-row')
   const tile=document.createElement('span')
   tile.className='sheet-tile'
   if(library)tile.append(source.querySelector('svg').cloneNode(true))
   else if(cv)tile.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 2.5h8l5 5v12a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-15a2 2 0 0 1 2-2ZM14 3v5h5M8 12h7M8 16h5"/></svg>'
   else tile.innerHTML=icon(artwork[key]||'folder')
   const active=source.hasAttribute('aria-current')||(!library&&key==='blog'&&location.pathname.includes('/blog/'))
   if(active)item.setAttribute('aria-current',source.getAttribute('aria-current')||'page')
   if(key==='contacts'||source.id==='download-all')item.classList.add('sheet-last')
   const label=source.querySelector('span')?.textContent||source.getAttribute('aria-label')||source.textContent
   const title=document.createElement('span')
   title.className='sheet-label'
   title.textContent=cv?'CV':label.trim()
   item.append(tile,title)
   if(cv){
     item.target=source.target
     item.rel=source.rel
     const arrow=document.createElement('span')
     arrow.setAttribute('aria-hidden','true')
     arrow.textContent='↗'
     arrow.className='sheet-external'
     item.append(arrow)
   }
   const count=source.querySelector('b')
   if(count){const badge=document.createElement('b');badge.textContent=count.textContent;item.append(badge)}
   list.append(item)
 }
 function show(){
   if(!breakpoint.matches||dialog.open)return
   languages.replaceChildren()
   for(const source of all(library?'#language a[hreflang]':'.mobile-lang a[hreflang]')){
     const chip=action(source,'sheet-chip')
     chip.lang=chip.hreflang=source.hreflang
     if(chip.lang===root.lang)chip.setAttribute('aria-current','true')
     if(!library)chip.hash=location.hash
     chip.textContent=chip.lang==='uk'?'Українська':'English'
     const flag=source.querySelector('span')
     if(flag)chip.prepend(flag.cloneNode(true))
     languages.append(chip)
   }
   list.replaceChildren()
   if(library){
     for(const source of all('#rail nav > *')){
       if(source.matches('[data-catlink]'))row(source)
       else if(source.matches('h2')){
         const label=document.createElement('div')
         label.className='sheet-caption'
         label.textContent=source.textContent
         list.append(label)
       }
     }
     row($('#download-all'))
   }else{
     all('#navlinks > a').forEach(row)
     const cv=$('.island .cv')
     if(cv)row(cv)
   }
   setMode()
   watcher.observe(root,{attributes:true,attributeFilter:['class']})
   trigger.setAttribute('aria-expanded','true')
   dialog.showModal()
   const current=list.querySelector('[aria-current]')||list.firstElementChild
   panel.scrollTop=0
   panel.focus({preventScroll:true})
   if(current&&current.getBoundingClientRect().bottom>panel.getBoundingClientRect().bottom){
     panel.scrollTop=current.getBoundingClientRect().top-panel.getBoundingClientRect().top-panel.clientHeight/2
   }
 }
 dialog.querySelector('.sheet-close').onclick=hide
 dialog.addEventListener('click',e=>{if(e.target===dialog)hide()})
 dialog.addEventListener('close',()=>{
   if(dialog.open)return
   watcher.disconnect()
   trigger.setAttribute('aria-expanded','false')
   list.replaceChildren()
   languages.replaceChildren()
 })
 breakpoint.addEventListener('change',hide)
 addEventListener('pagehide',hide)
 return {show,hide,get open(){return dialog.open}}
}
