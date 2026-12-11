// "Copiar link" do post: copia o endereço e confirma no próprio botão. Sem clipboard, o link abre normalmente.
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('[data-copy]');
  if (!a || !navigator.clipboard) return;
  e.preventDefault();
  navigator.clipboard.writeText(a.href).then(function () {
    var t = a.textContent;
    a.textContent = 'Link copiado';
    setTimeout(function () { a.textContent = t; }, 2000);
  });
});
