/* Carregamento adiado do AdSense (Tecnocracia).
   O adsbygoogle.js (~150 KB, muito JavaScript) só é baixado depois da primeira interação
   (rolar, tocar, clicar, teclar) ou "data-delay" ms após o evento load, o que vier primeiro.
   Assim ele não disputa banda nem CPU com o LCP e não pesa no TBT.
   Os blocos manuais (<ins class="ad-unit">) só são preenchidos quando chegam perto da tela
   ("data-margin"): cada um vira .adsbygoogle na hora e recebe seu push(), então o push sempre
   preenche aquele bloco. Blocos escondidos (largura 0, ex.: barra lateral no celular) são ignorados.
   Auto ads continua funcionando como configurado no painel: o script é o mesmo. */
(function () {
  var me = document.currentScript;
  if (!me) return;
  var client = me.getAttribute('data-client');
  var delay = parseInt(me.getAttribute('data-delay'), 10);
  var margin = me.getAttribute('data-margin') || '400px';
  var events = ['scroll', 'wheel', 'touchstart', 'pointerdown', 'keydown'];
  var started = false;

  function fill(ins) {
    if (ins.classList.contains('adsbygoogle') || !ins.offsetWidth) return false;
    ins.classList.add('adsbygoogle');
    try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
    return true;
  }

  function watch() {
    var units = document.querySelectorAll('ins.ad-unit');
    if (!units.length) return;
    if (!('IntersectionObserver' in window)) { units.forEach(fill); return; }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && fill(e.target)) io.unobserve(e.target);
      });
    }, { rootMargin: margin + ' 0px' });
    units.forEach(function (u) { io.observe(u); });
  }

  function start() {
    if (started) return;
    started = true;
    events.forEach(function (ev) { removeEventListener(ev, start, { passive: true }); });
    var s = document.createElement('script');
    s.async = true;
    s.crossOrigin = 'anonymous';
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + encodeURIComponent(client);
    document.head.appendChild(s);
    watch();
  }

  events.forEach(function (ev) { addEventListener(ev, start, { passive: true }); });
  if (delay >= 0) {
    var later = function () { setTimeout(start, delay); };
    if (document.readyState === 'complete') later(); else addEventListener('load', later);
  }
})();
