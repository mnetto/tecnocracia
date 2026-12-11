/* Google Analytics 4 adiado (Tecnocracia).
   O gtag.js (~180 KB) só é baixado depois da primeira interação (rolar, tocar, clicar, teclar)
   ou "data-delay" ms após o evento load, o que vier primeiro. Assim ele não disputa banda nem CPU
   com o LCP e não pesa no TBT. Custo: visitas que saem antes disso podem não ser contadas
   (o Cloudflare Web Analytics continua contando todas). */
(function () {
  var me = document.currentScript;
  if (!me) return;
  var id = me.getAttribute('data-id');
  var delay = parseInt(me.getAttribute('data-delay'), 10);
  var events = ['scroll', 'wheel', 'touchstart', 'pointerdown', 'keydown'];
  var started = false;

  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  window.gtag('js', new Date());
  window.gtag('config', id);

  function start() {
    if (started) return;
    started = true;
    events.forEach(function (ev) { removeEventListener(ev, start, { passive: true }); });
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
    document.head.appendChild(s);
  }

  events.forEach(function (ev) { addEventListener(ev, start, { passive: true }); });
  if (delay >= 0) {
    var later = function () { setTimeout(start, delay); };
    if (document.readyState === 'complete') later(); else addEventListener('load', later);
  }
})();
