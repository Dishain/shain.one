(() => {
  const reduced = matchMedia('(prefers-reduced-motion: reduce)')
  const mouse = matchMedia('(hover: hover) and (pointer: fine)')
  const buttons = '.address:not(.directory .address),.hero-in,.tele,.mail,.project a,.all-reviews,.telegram-button'
  for (const button of document.querySelectorAll(buttons)) {
    if(!button.matches('.address,.hero-in,.tele') && !button.querySelector(':scope > .mag-label')){
    const label = document.createElement('span')
    label.className = 'mag-label'
    label.append(...button.childNodes)
    button.append(label)
    }
    button.classList.add('magnetic')
    function reset() {
      button.style.removeProperty('--mx')
      button.style.removeProperty('--my')
    }
    button.addEventListener('pointermove', event => {
      if (!mouse.matches || reduced.matches || event.pointerType !== 'mouse') return
      const box = button.getBoundingClientRect()
      const x = (event.clientX - box.left) / box.width - .5
      const y = (event.clientY - box.top) / box.height - .5
      button.style.setProperty('--mx', x * Math.min(15, box.width * .22) + 'px')
      button.style.setProperty('--my', y * 10 + 'px')
    })
    for (const event of ['pointerleave','pointercancel','blur','click']) button.addEventListener(event,reset)
  }

  const draw = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) {
        if(entry.target.matches('.fun'))entry.target.classList.remove('drawn')
        continue
      }
      entry.target.classList.add('drawn')
      if(!entry.target.matches('.fun'))draw.unobserve(entry.target)
    }
  }, {threshold:.65})
  document.querySelectorAll('.ink,.fun').forEach(mark => draw.observe(mark))

  const tools = document.querySelector('.toolbelt')
  if (!tools) return
  const viewport = document.createElement('div')
  viewport.className = 'ticker'
  const track = document.createElement('div')
  tools.before(viewport)
  viewport.append(track)
  const copy = tools.cloneNode(true)
  copy.setAttribute('aria-hidden','true')
  track.append(tools,copy)
  const pause = document.createElement('button')
  pause.className = 'ticker-control'
  const uk = document.documentElement.lang === 'uk'
  let paused = false
  function state() {
    pause.setAttribute('aria-label', paused ? (uk?'Продовжити':'Resume animation') : (uk?'Призупинити':'Pause animation'))
    pause.textContent = paused ? '▶' : 'Ⅱ'
  }
  state()
  pause.onclick = () => {paused = !paused; state()}
  document.querySelector('#stack .section').append(pause)
  let offset = 0, width = 1, last = 0, dragging = false, previous = 0, hover = false
  function paint() {
    offset = (offset % width + width) % width
    track.style.transform = 'translateX(' + -offset + 'px)'
  }
  new ResizeObserver(() => {
    width = tools.getBoundingClientRect().width || 1
    paint()
  }).observe(tools)
  let frame
  function tick(now) {
    if (!paused && !hover && !dragging) {
      offset += Math.min(50,now-last)*.024
      paint()
    }
    last = now
    frame = requestAnimationFrame(tick)
  }
  let visible = false
  function update() {
    cancelAnimationFrame(frame)
    if (visible && !reduced.matches) frame=requestAnimationFrame(tick)
  }
  reduced.addEventListener('change',update)
  new IntersectionObserver(([entry])=>{visible=entry.isIntersecting;update()}).observe(viewport)
  viewport.onpointerenter = e => {hover = e.pointerType === 'mouse'}
  viewport.onpointerleave = () => {hover=false}
  viewport.onpointerdown = e => {
    if (reduced.matches) return
    previous=e.clientX
    dragging=true
    viewport.setPointerCapture(e.pointerId)
  }
  viewport.onpointermove = e => {
    if (!dragging) return
    offset+=previous-e.clientX
    previous=e.clientX
    paint()
  }
  viewport.onlostpointercapture=()=>{dragging=false}
})()

// Keep the regular dropdown usable until the shared mobile sheet is ready.
if(document.querySelector('#expand')&&document.querySelector('#navlinks')){
 const small=matchMedia('(max-width:900px)')
 const attach=()=>{
   if(!small.matches)return
   small.removeEventListener('change',attach)
   import('./mobile-nav.js?v=33af15ef').then(({mobileNavigation})=>{
     const toggle=document.querySelector('#expand')
     if(root.classList.contains('open'))toggle.click()
     const menu=mobileNavigation(toggle,small)
     toggle.onclick=menu.show
   }).catch(()=>{/* Original header navigation still works offline. */})
 }
 small.addEventListener('change',attach)
 attach()
}
for(const link of document.querySelectorAll('a[data-related-resource]')){
 link.addEventListener('click',e=>{
   if(e.button!==0||e.ctrlKey||e.altKey||e.shiftKey||e.metaKey||e.defaultPrevented)return
   try{sessionStorage.setItem('shain.library.entry',JSON.stringify({from:location.href,time:Date.now(),to:link.pathname}))}catch{}
 })
}
