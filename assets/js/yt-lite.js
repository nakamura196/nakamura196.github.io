// Replace a video thumbnail (_includes/video.html) with the YouTube player when it is clicked.
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a.yt-lite')
    if (!a || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return
    e.preventDefault()
    var f = document.createElement('iframe')
    f.className = 'yt-lite__player'
    f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.id + '?autoplay=1&rel=0'
    f.title = a.dataset.title
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'
    f.allowFullscreen = true
    f.referrerPolicy = 'strict-origin-when-cross-origin'
    a.replaceWith(f)
    f.focus()
  })
})()
