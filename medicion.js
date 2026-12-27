/* Google Tag Manager · Arq. Mario Noboa
   Un solo archivo para toda la página (principal y blog).
   El contenedor ya tiene conectado Google Analytics; otras etiquetas se añaden
   dentro de Tag Manager, sin tocar la página. */
var ID_GTM = 'GTM-52N26885';
var ID_ANALYTICS = 'G-KTE1F3VDW9';

(function () {
  // Solo mide en el dominio real: las vistas previas de Vercel no ensucian los datos.
  if (!/(^|\.)arknoboa\.com$/.test(location.hostname)) return;

  window.dataLayer = window.dataLayer || [];
  // Este formato llega directo a Analytics; un push simple solo lo ve Tag Manager.
  function evento(nombre, datos) { datos.send_to = ID_ANALYTICS; gtag('event', nombre, datos); }
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };
  dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtm.js?id=' + ID_GTM;
  document.head.appendChild(s);

  function lugar(a) {
    if (a.closest('.tool')) return 'herramienta';
    if (a.closest('header')) return 'encabezado';
    if (a.closest('.bar, .fija')) return 'barra movil';
    if (a.closest('.hero')) return 'portada';
    if (a.closest('article') && a.classList.contains('tl')) return 'servicio';
    if (a.closest('.svc-cta')) return 'servicios, boton final';
    if (a.closest('.fin')) return 'cierre';
    return 'contenido';
  }

  // Clic en cualquier botón de WhatsApp: el contacto que importa.
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="wa.me"]');
    if (a) evento('clic_whatsapp', { tema: a.dataset.m || 'caso de la herramienta', lugar: lugar(a) });
  });

  // Uso de la herramienta "¿Qué trámite le toca a tu obra?"
  document.addEventListener('change', function (e) {
    if (e.target.name === 'obra') evento('usa_herramienta', { obra: e.target.value });
  });
})();
