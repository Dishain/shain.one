(()=>{
 const uk=document.documentElement.lang==="uk"
 const t=(a,b)=>uk?b:a
 const live=location.origin==='https://shain.one' && !/electron/i.test(navigator.userAgent)
 const key='diivo-site-analytics-v1'
 let choice=''
 try{choice=localStorage.getItem(key)||''}catch{}
 const panel=document.createElement('aside')
 panel.className='preferences'
 panel.setAttribute('aria-label',t('Site analytics','Аналітика сайту'))
 panel.hidden=true
 panel.innerHTML='<p>'+t('Allow Microsoft Clarity to use cookies and record how you interact with this site?','Дозволити Microsoft Clarity використовувати файли cookie та записувати взаємодію із сайтом?')+' <a href="'+(uk?'/diivo/ua/':'/diivo/')+'privacy.html">'+t('Privacy','Конфіденційність')+'</a></p><button type="button">'+t('Decline','Відхилити')+'</button><button type="button">'+t('Allow','Дозволити')+'</button>'
 document.body.append(panel)
 const controls=document.querySelector('[data-settings]')
 if(controls)controls.onclick=()=>{panel.hidden=false;panel.querySelector('button').focus()}
 function consent(ok){
   if(!live)return
   if(ok&&!window.clarity){
    window.clarity=function(){(window.clarity.q=window.clarity.q||[]).push(arguments)}
    const tag=document.createElement('script')
    tag.async=true
    tag.src='https://www.clarity.ms/tag/xgaq94l7hn'
    document.head.append(tag)
   }
   window.clarity?.('consentv2',{analytics_Storage:ok?'granted':'denied',ad_Storage:'denied'})
 }
 if(choice==='yes')consent(true)
 else if(!choice&&live)panel.hidden=false
 panel.querySelectorAll('button').forEach((el,i)=>el.onclick=()=>{
  const wasGranted=choice==='yes'
  choice=i?'yes':'no'
  try{localStorage.setItem(key,choice)}catch{}
  consent(!!i)
  panel.hidden=true
  if(live&&wasGranted&&!i)location.reload()
 })
 function event(name){if(live&&choice==='yes')window.clarity?.('event',name)}
 document.addEventListener('click',e=>{
   const el=e.target.closest('button,a')
   if(!el)return
   if(el.dataset.os)event('download_click_'+el.dataset.os+'_'+el.dataset.slot)
   else if(el.matches('.peer'))event('agent_demo_'+el.dataset.agent)
   else if(el.matches('.ask')&&!el.closest('[data-result]'))event('hero_search_demo')
   else if(el.matches('a[href*="chromewebstore."]'))event('clipper_store_click')
   else if(el.matches('.how-link[aria-expanded=false]'))event('mcp_setup_open')
   else if(el.matches('a[data-guide]'))event('guide_'+el.dataset.guide)
   else if(el.matches('.post-cta'))event('guide_to_download')
 },true)
 const copy=document.querySelector('[data-copy]')
 if(copy)copy.onclick=async()=>{
    const source=copy.parentElement.querySelector('p')
    try{
     await navigator.clipboard.writeText(source.innerText)
     const label=t('Copy prompt','Копіювати запит')
     copy.textContent=t('Copied','Скопійовано')
     event('guide_prompt_copied')
     setTimeout(()=>copy.textContent=label,1900)
    }catch{const sel=getSelection();sel.removeAllRanges();sel.selectAllChildren(source);copy.textContent=t('Select and copy','Виділи та скопіюй')}
 }
 const progress=document.querySelector('.reading')
 if(progress){
   const end=document.querySelector('.post-end')
   function update(){
     const total=scrollY+end.getBoundingClientRect().top-innerHeight*.65
     progress.style.transform='scaleX('+Math.min(1,scrollY/Math.max(1,total))+')'
   }
   update()
   addEventListener('scroll',update,{passive:true})
   addEventListener('resize',update)
 }
})()
