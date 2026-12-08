/* ===== Taptop — shared page behaviour ===== */
(function(){
  // which country page is this? (set on <body data-country="iq">)
  const cc = document.body.dataset.country;
  const contacts = (window.TAPTOP_CONTACTS || {})[cc] || {};

  // fill every Telegram / WhatsApp link from contacts.js
  document.querySelectorAll('[data-tg]').forEach(a => { a.href = 'https://t.me/' + (contacts.telegram || ''); a.target = '_blank'; });
  document.querySelectorAll('[data-wa]').forEach(a => { a.href = 'https://wa.me/' + (contacts.whatsapp || ''); a.target = '_blank'; });

  // remember the chosen country for the country picker
  if (cc) try { localStorage.setItem('taptop-country', cc); } catch(e){}

  // floating coins in the hero
  const box = document.querySelector('.coins');
  if (box) {
    const n = window.innerWidth < 700 ? 14 : 26;
    for (let k = 0; k < n; k++) {
      const c = document.createElement('i'), size = 10 + Math.random() * 30, far = size < 18;
      c.style.cssText = `width:${size}px;height:${size}px;left:${Math.random()*100}%;top:${Math.random()*100}%;` +
        `opacity:${far ? .45 : .85};--b:${far ? 2 : 0}px;--r:${Math.random()*360}deg;--sx:${.45 + Math.random()*.55};` +
        `--d:${3.5 + Math.random()*2}s;--dl:${-Math.random()*5}s`;
      box.appendChild(c);
    }
  }

  // fade sections in on scroll
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), {threshold:.12});
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
})();
