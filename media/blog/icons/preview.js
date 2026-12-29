(() => {
  if (!window.HTMLDialogElement || !HTMLDialogElement.prototype.showModal) return
  const viewer = document.createElement('dialog')
  viewer.className = 'catalog-view'
  viewer.setAttribute('aria-labelledby', 'catalog-caption')
  viewer.innerHTML = '<form method="dialog"><strong id="catalog-caption"></strong><button type="submit" autofocus>×</button></form><img alt="">'
  const close = document.documentElement.lang === 'uk' ? 'Закрити' : 'Close'
  viewer.querySelector('button').setAttribute('aria-label',close)
  const image = viewer.querySelector('img')
  viewer.addEventListener('click', event => {
    if (event.target === viewer) viewer.close()
  })
  document.body.append(viewer)
  document.querySelectorAll('.icon-screenshot').forEach(link => {
    link.setAttribute('aria-haspopup','dialog')
    link.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return
      const thumb = link.querySelector('img')
      viewer.querySelector('strong').textContent = thumb.alt.split(' · ')[0]
      image.alt = thumb.alt
      image.src = thumb.src
      viewer.showModal()
      event.preventDefault()
    })
  })
})()
