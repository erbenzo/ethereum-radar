# Ethereum Radar

Observatorio semanal de valuación de Ethereum. Autor: Cachafaz. Público en https://ethereumradar.dev.ar.

- Hablá y escribí siempre en español rioplatense, claro y técnicamente preciso.
- La pregunta central es cuánto vale ETH según distintos criterios: razonamiento, crítica, argumentos de ambos lados y condiciones para superar a Bitcoin (el «flippening»).
- El autor pidió sacar, y no hay que volver a poner: el gráfico de radar, la sección que discutía qué porcentaje del precio es prima, la explicación a fondo del modelo de comisiones, el tablero de límites que obligaban a revisar el análisis, los modelos que valúan a Ethereum como negocio (flujo de comisiones y múltiplos de ingresos: con ese criterio habría que mirar igual a Bitcoin) y el registro público de cambios.
- Criterios de redacción del autor: los programas «se ejecutan», no «se cumplen solos»; valuar la red y el valor resultante de ETH es «difícil», no «nadie sabe»; ETH se compara más con petróleo digital que con oro digital; se destaca la independencia de bancos, gobiernos, fronteras y regulaciones opresivas; hasta 2021 se la criticaba por cara y poco expandible, las L2 lo resolvieron en buena parte y ahora se cuestiona que genera pocas comisiones.
- Nunca inventes datos ni fechas. No des recomendaciones de inversión ni precios objetivo.

## Publicación

GitHub Pages publica la rama `main` desde la raíz: **todo push a `main` sale en vivo**, y no hay compilación ni pruebas automáticas que frenen un error. El repositorio y todos sus archivos, incluido este, son públicos: no pongas claves, correos ni datos personales.

No toques `CNAME` (dominio) ni `.nojekyll`, salvo pedido expreso.

## Cómo está hecho

Un solo `index.html` con HTML, CSS y JavaScript sin librerías; lo único externo son las tipografías de Google Fonts. No agregues dependencias ni herramientas de compilación.

### Dos niveles de lectura

El lector elige **básico** (divulgación, palabras de todos los días, sin jerga) o **especializado** (académico, técnico y preciso). Las cifras y las conclusiones son las mismas; cambia cómo se explican. El valor vive en `<html data-nivel>`, se recuerda en el navegador y se puede compartir con `?nivel=especializado`.

- En `DATA`, un texto puede ser `'igual para los dos'` o `['básico', 'especializado']`. Todo texto nuevo con términos técnicos lleva las dos versiones.
- En el HTML fijo, `class="bas"` y `class="esp"`.
- La sección `#que-es` (qué es Ethereum, ether, objetivos, ideales, relevancia e impacto) existe solo en básico. El título de la portada es distinto en cada nivel.
- En básico, explicá o evitá palabras como L2, staking, stablecoin, DeFi, R² o capitalización. En especializado, usá el término exacto y aclará método y límites.

### Datos

- `const DATA` está entre los comentarios `DATOS: la actualización semanal edita solo este bloque` y `fin de los datos`. La actualización semanal no sale de ahí.
- `DATA.base` alimenta los modelos con `calc` (`met`, `defi`, `seg`, `oro`, `real`), las calculadoras, el flippening y las cifras `{clave}`. Los modelos con `fijo: [mínimo, central, máximo]` **no** se recalculan. `sup` nombra los tres escenarios de cada modelo.
- **Datos en vivo:** al entrar, el bloque «en vivo» (al final del script) consulta Binance (si falla, Coinbase), Coin Metrics Community y DefiLlama, reemplaza valores de `base`, tarjetas, trimestres y meses en memoria, y redibuja. Si una fuente falla o da un valor absurdo (más de 8 veces arriba o abajo del de respaldo), queda el de `DATA`. Las tarjetas con `k` son las que se actualizan solas y muestran las ventanas de 7, 20, 50 y 200 días; en comisiones, operaciones y usuarios se comparan promedios de 7 días y se muestra el de 30.
- `DATA.base` y las tarjetas con `k` son el respaldo: una vez por semana, igualá ese respaldo a lo que muestra la página en vivo y cambiá `actualizado`. A mano se cargan `staking`, `rwa`, `onzas` y las tarjetas sin `k`.
- Unidades de `base`: están en el comentario que la precede. `seguros` y `oro` se calculan (`estables + rwa`; `onza × onzas`).
- `correl`: correlación de rendimientos diarios a 90 días, al cierre de cada trimestre (Pearson sobre logaritmos). Se recalcula en vivo a 30, 90 y 200 días y agrega los trimestres que falten, hasta unos 11 meses atrás: guardá los cerrados al menos dos veces por año. `acciones` se carga a mano.
- `mejoras`: línea de tiempo de las actualizaciones de la red. `c`, `s`, `ok`, `n` y `x` son hechos; `v` (qué puede significar para ETH) es juicio. `pasadas`: rendimiento de ETH en los 30 días siguientes a cada actualización, en USD y frente a BTC, desde el cierre del día anterior.
- `agentes`: `embudo`, `registros`, `datos` y `proyecciones` son hechos; `vias` es juicio. No mezcles series de rastreadores distintos: cada uno filtra a su manera. Registros no son agentes activos.
- `conducta`: teorías sobre el comportamiento del mercado. Es juicio.
- Las estadísticas escritas en el HTML de `#correlaciones` y `#conducta` (días extremos, colas, inercia, mejores días) salen de Coin Metrics hasta el 31 de diciembre de 2026 y se recalculan una vez por año.
- Las `{clave}` se calculan en el mapa `K`. Funcionan en el HTML fijo de `<main>` y en los textos de `modelos`, `optimistas`, `pesimistas`, `condiciones`, `conducta`, `mejoras`, `agentes.datos`, `agentes.vias` y `tendencias.q` (no en títulos). En `novedades` y `agenda` se verían literales. No las reemplaces por números.
- Los textos de `DATA` se escapan: el HTML adentro no funciona.
- `tendencias`: `h` es la historia (`['AAAA-MM', valor]`, un solo punto por mes) y su último punto es el dato que se muestra. `fav` indica si que suba ayuda (1) o perjudica (-1) al valor de ETH, o si tiene efectos opuestos (0). La variación se calcula sola contra el punto más cercano a doce meses antes.
- Los textos no llevan escritas cifras que dependan del precio: usá claves como `{vreal}` (distancia al precio realizado), `{vmax}` (al máximo histórico) o `{comd}` (comisiones diarias). Las caídas anuales llevan el año («en 2026»).
- `metcalfe` (`precio` y `modelo`) y `relacion` son promedios trimestrales; `metcalfe.nube` es mensual. Están guardados hasta diciembre de 2026 y el bloque en vivo agrega lo que sigue, pero solo ve los últimos 420 días: guardá los trimestres y meses cerrados al menos dos veces por año. En enero, agregá a `anual` el año terminado.

Diseño: hermano de observatoriosingularidad.dev.ar y capitan.dev.ar. Bricolage Grotesque para títulos y Source Sans 3 para texto; secciones alternadas `.noche` y `.luz`, con los colores en variables CSS. Los gráficos SVG se dibujan al ancho real de la pantalla. La portada tiene que entrar completa en la primera pantalla. El gráfico de modelos llega siempre, como mínimo, a USD 10.000, con escala común o logarítmica.

## Hechos y juicios

**Hechos: se actualizan sin pedir permiso**, con fecha y fuente: `base`, `tendencias` (valores y fuentes), `mejoras` (fechas y contenido), `agentes` (datos), `novedades`, `agenda`, `actualizado`, y cifras observadas que quedaron viejas dentro de los textos.

**Juicios: solo con aprobación del autor**: supuestos y rangos de los modelos, el signo `fav`, puntajes, razonamientos, críticas, argumentos, condiciones, teorías, efectos esperados y lecturas. Si un dato los pone en duda, proponé qué cambiarías, por qué y con qué fuente. Lo aprobado se anota en `CAMBIOS.md`, lo más nuevo primero; no se muestra en la página.

## Actualización semanal (lunes)

1. `git pull --ff-only origin main` y leé `DATA` completo.
2. Buscá datos y hechos de los últimos 7 días. Verificá las fechas de actualizaciones de la red en fuentes oficiales: ethereum.org, `ethereum/EIPs` y `ethereum/consensus-specs`.
3. Abrí la página con conexión y copiá a `base` y a las tarjetas con `k` los valores en vivo. En las demás `tendencias`: con un dato nuevo de igual definición y unidad, agregá un punto a `h` (o reemplazá el del mismo mes) y actualizá `f`, `s`, `url` y, si cambió la historia, la lectura `q` en los dos niveles. Sin dato confiable, dejá el anterior con su fecha. No mezcles red principal con L2; si cambiás de fuente o dos difieren, decilo en `nota`.
4. `novedades`: de 2 a 5 nuevas, la más reciente primero, máximo 8, sin repetir. `agenda`: solo fechas confirmadas, en hora argentina (`ap: 1` si es aproximada); sacá las pasadas. Las dos llevan texto para cada nivel cuando hay términos técnicos. Las fechas `f` de ambas van en formato ISO.
5. `mejoras` y `agentes`: revisá el calendario en ethereum.org (`/roadmap/glamsterdam/`, `/roadmap/hegota/` y `/roadmap/security/quantum-resistance/`; si el sitio no abre, `public/content` del repositorio `ethereum/ethereum-org-website`). Cuando una actualización se activa, sacala de `mejoras`, y a los 30 días sumala a `pasadas`. Buscá datos nuevos de x402 y ERC-8004, siempre con la fecha y el método de quien los mide.
6. Actualizá `actualizado` («D de mes de AAAA»).
7. Revisá si se cumplió alguna señal (`p` en los argumentos, `h` en las condiciones) o si alguna tendencia cambió de dirección.
8. Verificá, subí y terminá con un resumen: señales cumplidas y tendencias que giraron, qué cambió (antes, ahora y fuente), qué quedó sin dato nuevo y propuestas de juicio.

Seguimiento: Glamsterdam se activa el 26 de enero de 2027. Reuní comisiones diarias en ETH desde el 27 de diciembre de 2026 y, con 30 días posteriores, compará antes y después.

## Verificar antes de subir

Con Playwright instalado, desde la raíz del repositorio:

La página pide datos a `data-api.binance.vision`, `api.exchange.coinbase.com`, `community-api.coinmetrics.io`, `api.llama.fi` y `stablecoins.llama.fi`. Para probarlos detrás de un proxy, pasale `proxy: {server: process.env.HTTPS_PROXY}` a `chromium.launch`. Probá también sin conexión: tiene que quedar el respaldo, sin errores.

```bash
node - <<'JS'
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, h] of [[1366, 650], [390, 664]]) for (const nivel of ['basico', 'especializado']) {
    const p = await b.newPage({viewport: {width: w, height: h}});
    p.on('pageerror', (e) => { console.log('ERROR', e.message); process.exitCode = 1; });
    await p.goto('file://' + process.cwd() + '/index.html?nivel=' + nivel);
    await p.waitForTimeout(1000);
    const r = await p.evaluate(() => ({ancho: document.documentElement.scrollWidth, portada: document.querySelector('.hero').offsetHeight,
      rotos: document.querySelector('main').innerText.match(/\{\w+\}|undefined|NaN|\[object/g)}));
    if (r.ancho > w || r.portada > h || r.rotos) process.exitCode = 1;
    console.log(w, nivel, JSON.stringify(r));
    await p.screenshot({path: `/tmp/radar-${w}-${nivel}.png`, fullPage: true});
  }
  await b.close();
})();
JS
```

Tiene que dar `ancho` y `portada` iguales a la pantalla y `rotos: null`, en los dos niveles. Mirá las capturas, revisá que los modelos den cifras razonables y confirmá con `git diff` que solo cambió lo previsto. En una actualización semanal, solo `DATA`.

Commit: `Actualización semanal AAAA-MM-DD`. Después del push, comprobá que `git ls-remote origin main` coincida con `git rev-parse HEAD`.
