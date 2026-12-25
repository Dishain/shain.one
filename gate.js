;(()=>{
 const form=document.querySelector('form'), field=form.elements.code, status=form.querySelector('output')
 const uk=document.documentElement.lang==='uk'
 const msg=(en,ua)=>status.textContent=uk?ua:en
 const cache='portfolio-case-session-v1'
 if(!window.crypto?.subtle){
  msg('Open this page over HTTPS or localhost.','Відкрийте сторінку через HTTPS або localhost.')
  form.querySelector('button').disabled=true
  return
 }
 const bytes=text=>Uint8Array.from(atob(text),c=>c.charCodeAt(0))
 async function unlock(code){
  if(form.inert)return
  form.inert=true
  try{
   const data=bytes(document.querySelector('#sealed').textContent)
   const source=await crypto.subtle.importKey('raw',new TextEncoder().encode(code),'PBKDF2',false,['deriveKey'])
   const key=await crypto.subtle.deriveKey({name:'PBKDF2',salt:data.slice(0,16),iterations:600000,hash:'SHA-256'},source,{name:'AES-GCM',length:256},false,['decrypt'])
   const result=await crypto.subtle.decrypt({name:'AES-GCM',iv:data.slice(16,28)},key,data.slice(28))
   const page=new DOMParser().parseFromString(new TextDecoder().decode(result),'text/html')
   for(const img of page.querySelectorAll('img[src^="data:image/"]')){
    const [header,data]=img.src.split(',')
    img.src=URL.createObjectURL(new Blob([bytes(data)],{type:header.slice(5,-7)}))
    if(img.closest('a'))img.closest('a').href=img.src
   }
   try{sessionStorage.setItem(cache,code)}catch{}
   const sources=[...page.querySelectorAll('script[src]')].map(el=>el.getAttribute('src'))
   page.querySelectorAll('script[src]').forEach(el=>el.remove())
   // The navigation inside archived cases predates the public PDF.
   for(const link of page.querySelectorAll('a.cv')){
    link.href='https://drive.google.com/file/d/1p0EsIBKGG6VYhCof3ne7c7-DQD0S9v-v/view'
    link.target='_blank'
    link.rel='noopener noreferrer'
   }
   const privacy=page.querySelector('.footline a[href*="privacy"]')
   if(privacy&&!page.querySelector('.resume-link')){
    const resume=page.createElement('a')
    resume.className='resume-link'
    resume.href=uk?'resume-uk.html':'resume.html'
    resume.textContent=uk?'Резюме':'Resume'
    privacy.before(resume)
   }
   document.head.replaceWith(page.head)
   document.body.replaceWith(page.body)
   for(const src of sources){
    const script=document.createElement('script')
    script.async=false
    script.src=src
    document.head.append(script)
   }
   if(location.hash)document.getElementById(location.hash.slice(1))?.scrollIntoView()
  }catch{
   try{sessionStorage.removeItem(cache)}catch{}
   form.inert=false
   msg('Incorrect password. Try again.','Неправильний пароль. Спробуйте ще раз.')
   field.select()
  }
 }
 form.onsubmit=e=>{e.preventDefault();unlock(field.value)}
 try{const saved=sessionStorage.getItem(cache);if(saved)unlock(saved)}catch{}
})()
