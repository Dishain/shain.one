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
 dialog.innerHTML='<div class="sheet-panel"><div class="sheet-tools"><div class="sheet-langs"></div><button type="button" class="sheet-mode"></button></div><div class="sheet-list"></div></div><button type="button" class="sheet-close">'+icon('close')+(uk?'Закрити':'Close')+'</button>'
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
   const key=source.hasAttribute('data-library-link')?'resources':source.hash?.slice(1)||'blog'
   const artwork={work:'shape',experience:'work',products:'box',blog:'pen',resources:'layers',contacts:'mail'}
   const item=action(source,'sheet-row')
   const tile=document.createElement('span')
   tile.className='sheet-tile'
   if(library)tile.append(source.querySelector('svg').cloneNode(true))
   else tile.innerHTML=icon(artwork[key]||'folder')
   const active=source.hasAttribute('aria-current')||(!library&&key==='blog'&&location.pathname.includes('/blog/'))
   if(active)item.setAttribute('aria-current',source.getAttribute('aria-current')||'page')
   if(key==='contacts'||source.id==='download-all')item.classList.add('sheet-last')
   const label=source.querySelector('span')?.textContent||source.getAttribute('aria-label')||source.textContent
   item.append(tile,label.trim())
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
   }else all('#navlinks > a').forEach(row)
   setMode()
   watcher.observe(root,{attributes:true,attributeFilter:['class']})
   trigger.setAttribute('aria-expanded','true')
   dialog.showModal()
   const current=list.querySelector('[aria-current]')||list.firstElementChild
   panel.scrollTop=0
   current?.focus({preventScroll:true})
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
