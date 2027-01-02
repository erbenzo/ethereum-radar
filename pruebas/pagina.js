/* Abre la página en dos tamaños y en los dos niveles, y falla si hay errores, textos rotos o algo que no entra en la pantalla.
   Uso, desde la raíz: node pruebas/pagina.js [carpeta para las capturas]
   Con SIN_DATOS=1 corta las fuentes en vivo y prueba el respaldo. */
const {chromium} = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const raiz = path.join(__dirname, '..'), TIPO = {'.html': 'text/html; charset=utf-8', '.woff2': 'font/woff2', '.png': 'image/png'};
(async () => {
  /* se sirve por http: la política de seguridad de la página no permite cargar las tipografías desde file:// */
  const s = http.createServer((q, r) => { const f = path.join(raiz, q.url.split('?')[0] === '/' ? 'index.html' : path.normalize(q.url.split('?')[0]));
    fs.readFile(f, (e, d) => { r.writeHead(e ? 404 : 200, {'Content-Type': TIPO[path.extname(f)] || 'application/octet-stream'}); r.end(e ? '' : d); }); });
  await new Promise((ok) => s.listen(0, '127.0.0.1', ok));
  const url = `http://127.0.0.1:${s.address().port}/`, proxy = process.env.HTTPS_PROXY && {server: process.env.HTTPS_PROXY, bypass: '127.0.0.1'};
  const b = await chromium.launch(proxy ? {proxy} : {}), sale = process.argv[2];
  const falla = (...t) => { console.log('ERROR', ...t); process.exitCode = 1; };
  for (const [w, h] of [[1366, 650], [390, 664]]) for (const nivel of ['basico', 'especializado']) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    p.on('pageerror', (e) => falla(e.message));
    p.on('console', (m) => { if (/Content Security Policy/.test(m.text())) falla(m.text()); });
    if (process.env.SIN_DATOS) await p.route((u) => u.hostname !== '127.0.0.1', (r) => r.abort());
    await p.goto(url + '?nivel=' + nivel);
    await p.waitForFunction(() => !document.getElementById('stamp').textContent.startsWith('Buscando'), null, {timeout: 40000}).catch(() => falla('los datos no terminaron de cargar'));
    const r = await p.evaluate(async () => { await document.fonts.ready; return {ancho: document.documentElement.scrollWidth, portada: document.querySelector('.hero').offsetHeight,
      rotos: document.querySelector('main').innerText.match(/\{\w+\}|undefined|NaN|\[object/g), modelos: document.querySelectorAll('#mds .md').length,
      letras: [...document.fonts].filter((f) => f.status === 'loaded').length, datos: document.getElementById('stamp').textContent}; });
    if (r.ancho > w || r.portada > h || r.rotos || r.modelos !== 7 || r.letras < 2) falla('no cumple lo esperado');
    console.log(w, nivel, JSON.stringify(r));
    if (sale) await p.screenshot({path: path.join(sale, `radar-${w}-${nivel}.png`), fullPage: true});
    await p.close();
  }
  await b.close(); s.close();
})();
