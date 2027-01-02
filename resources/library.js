(() => {
  'use strict'
  const one = selector => document.querySelector(selector)
  const each = selector => [...document.querySelectorAll(selector)]
  const html = document.documentElement
  const ua = html.lang === 'uk'
  const t = (en,uk) => ua ? uk : en
  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  const mobile = matchMedia('(max-width:760px)')
  const results = one('.results'), q = one('#query'), price = one('#pricing'), order = one('#order')
  const download = one('#download'), back = one('#back')
  const language=one('#language'),dialog=one('#export-dialog'),confirmExport=one('#export-confirm')
  const menu = each('[data-catlink]')
  const railNav=one('#rail nav')
  function fadeEdges(){
    const remaining=railNav.scrollHeight-railNav.clientHeight-railNav.scrollTop
    railNav.style.setProperty('--fade-top',railNav.scrollTop>1?'14px':'0px')
    railNav.style.setProperty('--fade-bottom',remaining>1?'14px':'0px')
  }
  railNav.addEventListener('scroll',fadeEdges,{passive:true})
  if(window.ResizeObserver)new ResizeObserver(fadeEdges).observe(railNav)
  const entryKey = 'shain.library.entry'
  const read = (key,def) => {try{return JSON.parse(localStorage.getItem('shain.library.'+key)) ?? def}catch{return def}}
  const write = (key,v) => {try{localStorage.setItem('shain.library.'+key,JSON.stringify(v));return true}catch{return false}}
  const record = (name,fields={}) => {
    if(window.portfolioAnalyticsConsent!==true)return
    window.clarity?.('event',name)
    window.gtag?.('event',name,{resource_group:category,...fields})
  }
  let notice
  const toast = msg => {
    clearTimeout(notice)
    one('.note').textContent=msg
    notice=setTimeout(()=>one('.note').textContent='',2100)
  }
  // An entry belongs to this history item. Direct visits never inherit an old "back" URL.
  const source = s => {
    try{
      const u=new URL(s)
      return u.origin===location.origin && !u.pathname.startsWith('/resources/') && !u.username && !u.password ? u : null
    }catch{return null}
  }
  let previous=source(history.state?.librarySource)
  try{
    const token=JSON.parse(sessionStorage.getItem(entryKey))
    sessionStorage.removeItem(entryKey)
    const from=source(token?.from)
    const ref=source(document.referrer || window.navigation?.activation?.from?.url)
    if(from && (!ref || ref.pathname===from.pathname) && token.to===location.pathname && Math.abs(Date.now()-token.time)<60000){
      previous=from
      history.replaceState({...history.state,librarySource:from.href},'')
    }
  }catch{}
  try{
    const langKey='shain.library.lang'
    const swap=JSON.parse(sessionStorage.getItem(langKey))
    sessionStorage.removeItem(langKey)
    if(swap?.to===location.pathname && Math.abs(Date.now()-swap.at)<60000 && (!document.referrer || (new URL(document.referrer).origin===location.origin && new URL(document.referrer).pathname.startsWith('/resources/')))){
      previous=source(swap.from)
      history.replaceState({...history.state,librarySource:previous?.href,librarySaved:!!swap.saved},'')
    }
  }catch{}
  if(previous)back.href=previous.href
  back.addEventListener('click',e=>{
    if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return
    // Let navigation happen immediately. The destination animates from this
    // button, including its current language after a language switch.
    if(!reduced.matches){
      const {left,top,width,height}=back.getBoundingClientRect()
      try{
        sessionStorage.setItem('shain.library.return',JSON.stringify({
          to:back.pathname,time:Date.now(),left,top,width,height,uk:ua,dark:html.classList.contains('dark')
        }))
      }catch{}
    }
    if(!previous||history.length<2)return
    const api=window.navigation
    if(api?.currentEntry&&api.entries()[api.currentEntry.index-1]?.url!==previous.href)return
    e.preventDefault()
    history.back()
  })
  let openPicker=null
  function closePicker(restore=false){
    if(!openPicker)return
    const button=openPicker.querySelector('.tool')
    button.setAttribute('aria-expanded','false')
    openPicker.querySelector('.choices').hidden=true
    openPicker=null
    if(restore)button.focus({preventScroll:true})
  }
  function updatePicker(picker,value){
    const button=picker.querySelector('.tool')
    picker.dataset.value=value
    const choices=[...picker.querySelectorAll('[data-choice]')]
    let active
    for(const choice of choices){
      const on=choice.dataset.choice===value
      if(on)active=choice
      choice.setAttribute('aria-pressed',String(on))
    }
    button.classList.toggle('applied',active!==choices[0])
    button.title=button.getAttribute('aria-label')+' · '+active.textContent
    button.setAttribute('aria-description',active.textContent)
  }
  for(const picker of [price,order]){
    const button=picker.querySelector('.tool')
    const choices=[...picker.querySelectorAll('[data-choice]')]
    updatePicker(picker,choices[0].dataset.choice)
    button.onclick=()=>{
      const opening=picker!==openPicker
      closePicker()
      if(!opening)return
      openPicker=picker
      button.setAttribute('aria-expanded','true')
      picker.querySelector('.choices').hidden=false
      picker.querySelector('[aria-pressed=true]').focus({preventScroll:true})
    }
    for(const choice of choices)choice.onclick=()=>{
      updatePicker(picker,choice.dataset.choice)
      closePicker(true)
      filter()
    }
    picker.onkeydown=e=>{
      if(!['ArrowDown','ArrowUp','Home','End'].includes(e.key))return
      e.preventDefault()
      if(openPicker!==picker){button.click();return}
      const i=choices.indexOf(document.activeElement)
      const next=e.key==='Home'?0:e.key==='End'?choices.length-1:i+(e.key==='ArrowDown'?1:-1)
      choices[(next+choices.length)%choices.length].focus({preventScroll:true})
    }
  }
  for(const event of ['pointerdown','focusin'])document.addEventListener(event,e=>{
    if(openPicker&&!openPicker.contains(e.target))closePicker()
    if(language.open&&!language.contains(e.target))language.open=false
  })
  const setDrawer = open => {
    closePicker()
    language.open=false
    const wasOpen=html.classList.contains('drawer')
    html.classList.toggle('drawer',open)
    one('#open-menu').setAttribute('aria-expanded',String(open))
    one('.scrim').hidden=!open
    for(const node of [one('main'),back,one('.mobile-head')])node.inert=open
    if(open)one('#hide').focus()
    else if(wasOpen&&mobile.matches)one('#open-menu').focus({preventScroll:true})
  }
  const opener=one('#open-menu')
  let categories
  opener.onclick=()=>setDrawer(true)
  function attachMenu(){
    if(!mobile.matches)return
    mobile.removeEventListener('change',attachMenu)
    import('../mobile-nav.js').then(({mobileNavigation})=>{
      if(html.classList.contains('drawer'))setDrawer(false)
      categories=mobileNavigation(opener,mobile,true)
      opener.onclick=()=>{
        closePicker()
        language.open=false
        categories.show()
      }
    }).catch(()=>{/* Keep the original links available if the module cannot load. */})
  }
  mobile.addEventListener('change',attachMenu)
  attachMenu()
  one('#hide').onclick=one('.scrim').onclick=()=>setDrawer(false)
  mobile.addEventListener('change',()=>setDrawer(false))
  document.addEventListener('keydown',e=>{
    if(dialog.open||categories?.open)return
    if(e.key==='Escape'){
      if(language.open){
        language.open=false
        language.querySelector('summary').focus()
      }
      else if(openPicker)closePicker(true)
      else if(html.classList.contains('drawer'))setDrawer(false)
      else if(q.value){q.value='';filter()}
      else q.blur()
    }
    if(((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k')||(e.key==='/'&&!e.metaKey&&!e.ctrlKey&&!e.altKey&&!/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))){
      e.preventDefault();if(html.classList.contains('drawer'))setDrawer(false);q.focus();q.select()
    }
  })
  if(!/Mac|iPhone|iPad/.test(navigator.platform))one('kbd').textContent='Ctrl K'
  let category=document.body.dataset.library
  let entries=each('.entry'), current=[], fetchID=0
  const label=cat=>menu.find(m=>m.dataset.catlink===cat).querySelector('span').textContent
  const getSaved=()=>{const v=read('saved',[]);return new Set(Array.isArray(v)?v.filter(x=>typeof x==='string'):[])}
  let saved=getSaved()
  const normalize=s=>s.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'').trim()
  function setView(mode){
    const list=mode==='list'
    results.classList.toggle('list',list)
    one('.grid-btn').setAttribute('aria-pressed',String(!list))
    one('.list-btn').setAttribute('aria-pressed',String(list))
  }
  for(const name of ['grid','list'])one('.'+name+'-btn').onclick=()=>{setView(name);write('view',name)}
  function showSaved(){
    one('#saved-total').textContent=saved.size
    for(const card of entries){
      const on=saved.has(card.dataset.id),button=card.querySelector('.save')
      button.setAttribute('aria-pressed',String(on))
      button.title=on?t('Remove from saved','Вилучити зі збережених'):t('Save in this browser','Зберегти в цьому браузері')
      button.setAttribute('aria-label',button.title+' · '+card.querySelector('h2').textContent)
    }
  }
  const hasFilters=()=>Boolean(q.value.trim()||price.dataset.value)
  // Build searchable text only for actual queries. Dropped categories can be collected.
  const index=new WeakMap()
  function searchable(item){
    if(!index.has(item)){
      const d=item.dataset
      const fields=[item.querySelector('.copy').textContent,d.tags,d.cat,d.id,item.querySelector('.visit').hostname]
      index.set(item,normalize(fields.join(' ')))
    }
    return index.get(item)
  }
  function filter(){
    const tokens=normalize(q.value).split(/\s+/).filter(Boolean)
    current=entries.filter(item=>{
      const d=item.dataset
      const matches=(category!=='saved'||saved.has(d.id)) && (!price.dataset.value||price.dataset.value===d.type)
      item.hidden=!matches||!tokens.every(token=>searchable(item).includes(token))
      return !item.hidden
    })
    if(order.dataset.value==='az')current.sort((a,b)=>a.querySelector('h2').textContent.localeCompare(b.querySelector('h2').textContent))
    if(order.dataset.value==='new')current.sort((a,b)=>b.dataset.date.localeCompare(a.dataset.date))
    current.forEach((card,i)=>{card.style.order=i})
    // Keep focus and screen-reader order aligned with the visual order.
    if(document.activeElement?.closest('.entry')==null){
      const nodes=Array.from(results.children).filter(el=>!el.hidden)
      if(nodes.some((el,i)=>el!==current[i]))results.append(...current)
    }
    one('#number').textContent=current.length
    one('#empty').hidden=!!current.length
    const noSaved=category==='saved'&&!saved.size
    one('#empty h2').textContent=noSaved?t('No saved resources yet','Ще нічого не збережено'):t('No matches','Збігів немає')
    one('#empty p').textContent=noSaved?t('Use the bookmark icon on any resource to keep it in this browser.','Натисни на закладку біля ресурсу, щоб зберегти його в цьому браузері.'):t('Try another search or clear the price filter.','Зміни запит або прибери фільтр вартості.')
    const filtered=hasFilters()
    download.disabled=!current.length
    download.hidden=category==='all'&&!filtered&&!mobile.matches
    const scope=filtered?t('Filtered results','Результати пошуку й фільтрів'):label(category)
    download.dataset.hint=t('Download bookmarks','Завантажити закладки')+' · '+scope+' ('+current.length+')'
    download.setAttribute('aria-label',download.dataset.hint)
  }
  function paint(){
    document.body.dataset.library=category
    one('h1').textContent=results.ariaLabel=label(category)
    for(const m of menu){
      if(m.dataset.catlink===category)m.setAttribute('aria-current','page')
      else m.removeAttribute('aria-current')
    }
    const active=menu.find(m=>m.dataset.catlink===category)
    one('#lead').textContent=active.dataset.lead
    if(!mobile.matches){
      const row=active.getBoundingClientRect(),box=railNav.getBoundingClientRect()
      if(row.top<box.top+12||row.bottom>box.bottom-12)railNav.scrollTop+=row.top-box.top-(box.height-row.height)/2
    }
    showSaved();filter()
  }
  async function visit(dest,savedOnly=false){
    const url=new URL(dest,location.href)
    const request=++fetchID
    if(html.classList.contains('drawer'))setDrawer(false)
    q.value='';updatePicker(price,'')
    const target=savedOnly?'saved':menu.find(m=>m.href===url.href)?.dataset.catlink
    if(!target)return
    if(url.pathname!==location.pathname){
      try{
        const res=await fetch(url)
        if(!res.ok)throw Error()
        const doc=new DOMParser().parseFromString(await res.text(),'text/html')
        if(request!==fetchID)return
        if(!doc.querySelector('.results .entry') || doc.documentElement.lang!==html.lang)throw Error()
        results.replaceChildren(...doc.querySelectorAll('.results .entry'))
        entries=each('.entry')
        for(const link of language.querySelectorAll('a')){
          link.href=doc.querySelector('#language a[hreflang="'+link.hreflang+'"]').href
        }
        for(const sel of ['title','meta[name="description"]','link[rel=canonical]','script[type="application/ld+json"]','meta[property="og:title"]','meta[property="og:description"]','meta[property="og:url"]','link[hreflang="uk"]','link[hreflang="en"]','link[hreflang="x-default"]']){
          one(sel).replaceWith(doc.querySelector(sel))
        }
      }catch{if(request===fetchID)location.replace(url);return}
    }
    category=target
    history.replaceState({...history.state,librarySaved:savedOnly},'',url)
    paint()
    window.scrollTo({top:0,behavior:'instant'})
    if(!reduced.matches)results.animate([{opacity:.3,transform:'translateY(5px)'},{opacity:1,transform:'none'}],{duration:225,easing:'ease-out'})
    record('resource_category')
  }
  const unmodified=e=>!e.defaultPrevented&&e.button===0&&!e.metaKey&&!e.ctrlKey&&!e.shiftKey&&!e.altKey
  for(const m of menu)m.onclick=e=>{
    if(!unmodified(e))return
    e.preventDefault()
    visit(m.href||menu[0].href,!m.href)
  }
  one('.signature').addEventListener('click',e=>{
    if(!unmodified(e))return
    e.preventDefault()
    visit(menu[0].href)
  })
  language.addEventListener('click',e=>{
    const link=e.target.closest('a')
    if(!link||!unmodified(e))return
    e.preventDefault()
    language.open=false
    if(link.hreflang===html.lang){
      language.querySelector('summary').focus()
      return
    }
    const to=new URL(link.href)
    // Language changes replace this library entry, leaving the previous site page intact.
    try{
      sessionStorage.setItem('shain.library.lang',JSON.stringify({to:to.pathname,from:previous?.href,at:Date.now(),saved:category==='saved'}))
    }catch{}
    location.replace(to)
  })
  one('#empty button').onclick=()=>visit(menu[0].href)
  q.oninput=filter
  mobile.addEventListener('change',filter)
  results.addEventListener('click',e=>{
    const button=e.target.closest('.save')
    const card=e.target.closest('.entry')
    if(!card)return
    const id=card.dataset.id
    if(!button){if(e.target.closest('.visit,.companion'))record('resource_visit',{resource_id:id});return}
    const on=saved.has(id)
    if(on)saved.delete(id);else saved.add(id)
    const stored=write('saved',[...saved])
    showSaved();filter()
    if(card.hidden)(current[0]?.querySelector('.save')||one('#empty button')).focus()
    record(on?'resource_unsave':'resource_save',{resource_id:id})
    toast(!stored?t('Saved for this tab only','Збережено лише на цій вкладці'):on?t('Removed from saved','Вилучено зі збережених'):t('Saved in this browser','Збережено в цьому браузері'))
  })
  addEventListener('storage',e=>{if(e.key==='shain.library.saved'){saved=getSaved();showSaved();filter()}})
  const escape=s=>s.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;')
  function exportSelection(){
    const lines=['<!DOCTYPE NETSCAPE-Bookmark-file-1>','<META HTTP-EQUIV="Content-Type" CONTENT="text/html; charset=UTF-8">','<TITLE>shain.one</TITLE>','<H1>shain.one</H1>','<DL><p>','<DT><H3>SHAIN · '+escape(label(category))+'</H3>','<DL><p>']
    const groups=new Map()
    for(const card of current){
      const k=category==='all'||category==='saved'?card.dataset.cat:category
      if(!groups.has(k))groups.set(k,[])
      groups.get(k).push('<DT><A HREF="'+escape(card.querySelector('a').href)+'">'+escape(card.querySelector('h2').textContent)+'</A>')
    }
    for(const [k,links] of groups){
      if(groups.size>1)lines.push('<DT><H3>'+escape(label(k))+'</H3>','<DL><p>')
      lines.push(...links)
      if(groups.size>1)lines.push('</DL><p>')
    }
    lines.push('</DL><p>','</DL><p>')
    return URL.createObjectURL(new Blob([lines.join('\n')],{type:'text/html;charset=utf-8'}))
  }
  const plural=new Intl.PluralRules(html.lang)
  function openExport(all){
    if(dialog.open||(!all&&!current.length))return
    closePicker()
    language.open=false
    const group=all?'all':category
    const filtered=!all&&hasFilters()
    const count=all?Number(menu.find(m=>m.dataset.catlink==='all').querySelector('b').textContent):current.length
    const word=ua?({one:'закладка',few:'закладки',many:'закладок'}[plural.select(count)]||'закладок'):(count===1?'bookmark':'bookmarks')
    one('#export-scope').textContent=label(group)
    one('#export-meta').textContent=(filtered?t('Filtered','За фільтрами')+' · ':'')+count+' '+word+' · HTML'
    // Keep the file and count tied to the selection at the moment the dialog opens.
    confirmExport.href=filtered||group==='saved'?exportSelection():'/resources/downloads/'+group+'.html'
    confirmExport.download='shain-'+group+(filtered?'-filtered':'')+'.html'
    const fields={resource_count:count,resource_group:group,resource_filtered:filtered}
    confirmExport.onclick=()=>record('resource_bookmarks_download',fields)
    dialog.showModal()
  }
  one('#download-all').onclick=()=>openExport(true)
  download.onclick=()=>openExport(false)
  one('#dismiss').onclick=()=>dialog.close()
  dialog.onclick=e=>{if(e.target===dialog)dialog.close()}
  dialog.addEventListener('close',()=>{
    if(dialog.open)return
    if(confirmExport.protocol==='blob:')URL.revokeObjectURL(confirmExport.href)
    confirmExport.removeAttribute('href')
    confirmExport.onclick=null
  })
  if(history.state?.librarySaved)category='saved'
  setView(read('view','grid'))
  paint();html.classList.add('ready')
})()
