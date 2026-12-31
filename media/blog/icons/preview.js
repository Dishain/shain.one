(() => {
  // Keep the original URL available for copying and for browsers without JS.
  const bookmarks = document.querySelector('.bookmark-link[download]')
  if (bookmarks) {
    bookmarks.addEventListener('click', async event => {
      if (event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
      // Measure the user's request once, including keyboard and native downloads.
      if (event.isTrusted && event.button === 0) window.metric?.('event', 'icon_bookmarks_download')
      if (!window.fetch || !URL.createObjectURL) return
      event.preventDefault()
      const file = document.createElement('a')
      file.download = bookmarks.download
      file.href = bookmarks.href
      try {
        const response = await fetch(bookmarks.href)
        if (response.ok) file.href = URL.createObjectURL(await response.blob())
      } catch {
        // Let the browser handle the direct download if the request failed.
      }
      file.click()
      if (file.protocol === 'blob:') setTimeout(() => URL.revokeObjectURL(file.href), 60000)
    })
  }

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
