/* Tarjeta flotante del juego La resistencia churrera (campaña hasta el 31-01-2027).
   Para añadir un idioma: rellena su entrada en TEXTOS (sin ella, se usa el inglés). */
(function () {
  'use strict';

  var FIN = new Date('2027-02-01T00:00:00+01:00'); // se apaga sola después del 31-01-2027
  var CLAVE = 'pallaresa-flotante-juego';
  var DIAS = 30;

  var TEXTOS = {
    ca: { frase: 'La resistencia churrera: el cambrer de La Pallaresa defensa el carrer de Petritxol a cop de xurros.', boto: 'Descobreix el joc', tancar: 'Tanca', etiqueta: 'Joc de la casa', nova: "s'obre en una pestanya nova" },
    es: { frase: 'La resistencia churrera: el camarero de La Pallaresa defiende la calle de Petritxol a golpe de churros.', boto: 'Descubre el juego', tancar: 'Cerrar', etiqueta: 'Juego de la casa', nova: 'se abre en una pestaña nueva' },
    en: { frase: 'Churro Uprising: La Pallaresa\u2019s waiter defends Carrer de Petritxol armed with churros.', boto: 'Discover the game', tancar: 'Close', etiqueta: 'Our own game', nova: 'opens in a new tab' },
    fr: { frase: 'Churro Uprising\u00a0: le serveur de La Pallaresa défend la rue Petritxol à coups de churros.', boto: 'Découvrir le jeu', tancar: 'Fermer', etiqueta: 'Notre propre jeu', nova: "s’ouvre dans un nouvel onglet" },
    de: { frase: 'Churro Uprising: der Kellner von La Pallaresa verteidigt die Carrer de Petritxol mit Churros.', boto: 'Zum Spiel', tancar: 'Schließen', etiqueta: 'Unser eigenes Spiel', nova: 'öffnet in einem neuen Tab' },
    it: { frase: 'Churro Uprising: il cameriere della Pallaresa difende la via Petritxol a colpi di churros.', boto: 'Scopri il gioco', tancar: 'Chiudi', etiqueta: 'Un gioco tutto nostro', nova: 'si apre in una nuova scheda' },
    ja: { frase: 'Churro Uprising：La Pallaresaのウェイターがチュロスでペトリチョル通りを守ります。', boto: 'ゲームを見る', tancar: '閉じる', etiqueta: '当店オリジナルゲーム', nova: '新しいタブで開きます' },
    ko: { frase: 'Churro Uprising: La Pallaresa의 웨이터가 추로스로 Petritxol 거리를 지킵니다.', boto: '게임 알아보기', tancar: '닫기', etiqueta: '저희가 직접 만든 게임', nova: '새 탭에서 열립니다' },
    zh: { frase: 'Churro Uprising：La Pallaresa的服务员用吉事果保卫 Petritxol 街。', boto: '了解这款游戏', tancar: '关闭', etiqueta: '我们自己的游戏', nova: '在新标签页中打开' }
  };
  var RUTA = { ca: 'ca', es: 'es', en: 'en', fr: 'en', de: 'en', it: 'en', ja: 'en', ko: 'en', zh: 'en' };  // el juego solo tiene ca/es/en

  if (new Date() >= FIN) return;
  try {
    var hasta = parseInt(localStorage.getItem(CLAVE) || '0', 10);
    if (hasta && Date.now() < hasta) return;
  } catch (e) { return; }

  var lang = (document.documentElement.lang || 'en').toLowerCase().split('-')[0];
  var t = TEXTOS[lang] || TEXTOS.en;
  var ruta = TEXTOS[lang] ? RUTA[lang] : 'en';
  var NOM = ruta === 'en' ? 'Churro Uprising' : 'La resistencia churrera'; // el nombre no se traduce al catalán
  var url = 'https://laresistenciachurrera.com/' + ruta + '/?utm_source=pallaresa&utm_medium=web&utm_campaign=flotante';

  var css =
    '.cvc-flot{position:fixed;z-index:900;left:12px;right:12px;bottom:12px;max-width:380px;margin-left:auto;' +
    'display:flex;gap:12px;align-items:center;padding:12px 40px 12px 12px;background:#F5E9D7;color:#2B1F16;' +
    'border:1px solid #C9A961;border-radius:12px;box-shadow:0 6px 24px rgba(43,31,22,.25);' +
    'font:15px/1.35 Lora,Georgia,serif;transform:translateY(0);opacity:1;transition:transform .35s ease,opacity .35s ease}' +
    '.cvc-flot.cvc-oculta{transform:translateY(120%);opacity:0}' +
    '.cvc-flot img{width:56px;height:56px;border-radius:12px;flex:none}' +
    '.cvc-flot p{margin:0 0 8px}' +
    '.cvc-flot .cvc-btn{display:inline-block;padding:7px 14px;border-radius:999px;background:#5D4037;color:#fff;' +
    'font:600 14px/1.2 Inter,-apple-system,sans-serif;text-decoration:none}' +
    '.cvc-flot .cvc-btn:hover{background:#3E2723}' +
    '.cvc-flot .cvc-x{position:absolute;top:4px;right:4px;width:36px;height:36px;border:0;background:none;' +
    'color:#5a4a3a;font-size:22px;line-height:1;cursor:pointer;border-radius:50%}' +
    '.cvc-flot a:focus-visible,.cvc-flot .cvc-x:focus-visible{outline:3px solid #6B2737;outline-offset:2px}' +
    '@media (min-width:700px){.cvc-flot{right:20px;bottom:20px;left:auto}}' +
    '@media (prefers-reduced-motion:reduce){.cvc-flot{transition:none}}';

  var mostrada = false;
  function mostrar() {
    if (mostrada) return;
    mostrada = true;
    window.removeEventListener('scroll', alScroll);

    var st = document.createElement('style');
    st.textContent = css;
    document.head.appendChild(st);

    var caja = document.createElement('aside');
    caja.className = 'cvc-flot cvc-oculta';
    caja.setAttribute('role', 'complementary');
    caja.setAttribute('aria-label', t.etiqueta);
    caja.innerHTML =
      '<img src="/assets/img/churros-vs-chips-icon.webp" alt="" width="56" height="56" decoding="async">' +
      '<div><p></p><a class="cvc-btn" target="_blank" rel="noopener"></a></div>' +
      '<button type="button" class="cvc-x">\u00d7</button>';
    caja.querySelector('p').textContent = t.frase;
    var a = caja.querySelector('a');
    a.href = url;
    a.textContent = t.boto;
    var sr = document.createElement('span');
    sr.className = 'sr-only';
    sr.textContent = ' ' + NOM + ' (' + t.nova + ')';
    a.appendChild(sr);
    var x = caja.querySelector('.cvc-x');
    x.setAttribute('aria-label', t.tancar);

    function cerrar(devolverFoco) {
      try { localStorage.setItem(CLAVE, String(Date.now() + DIAS * 864e5)); } catch (e) {}
      document.removeEventListener('keydown', alTeclado);
      var dentro = caja.contains(document.activeElement);
      caja.parentNode && caja.parentNode.removeChild(caja);
      if (dentro && devolverFoco) document.body.focus();
    }
    function alTeclado(ev) { if (ev.key === 'Escape' || ev.key === 'Esc') cerrar(true); }
    x.addEventListener('click', function () { cerrar(true); });
    a.addEventListener('click', function () { cerrar(false); });
    document.addEventListener('keydown', alTeclado);

    document.body.appendChild(caja);
    requestAnimationFrame(function () { requestAnimationFrame(function () { caja.classList.remove('cvc-oculta'); }); });
  }
  function alScroll() { if (window.scrollY > 400) mostrar(); }

  function arrancar() {
    setTimeout(mostrar, 4000);
    window.addEventListener('scroll', alScroll, { passive: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', arrancar);
  else arrancar();
})();
