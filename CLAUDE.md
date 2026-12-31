# Ethereum Radar

Observatorio semanal de valuación de Ethereum. Autor: Cachafaz. Público en https://ethereumradar.dev.ar.

- Hablá y escribí siempre en español rioplatense, claro y técnicamente preciso.
- La pregunta central es cuánto vale ETH según distintos criterios: razonamiento, crítica, argumentos de ambos lados y condiciones para superar a Bitcoin (el «flippening»). No vuelvas a poner un gráfico de radar: se sacó porque no había un centro al que apuntar.
- Nunca inventes datos ni fechas. No des recomendaciones de inversión ni precios objetivo.

## Publicación

GitHub Pages publica la rama `main` desde la raíz: **todo push a `main` sale en vivo**, y no hay compilación ni pruebas automáticas que frenen un error. El repositorio y todos sus archivos, incluido este, son públicos: no pongas claves, correos ni datos personales.

No toques `CNAME` (dominio) ni `.nojekyll`, salvo pedido expreso.

## Cómo está hecho

Un solo `index.html` con HTML, CSS y JavaScript sin librerías; lo único externo son las tipografías de Google Fonts. No agregues dependencias ni herramientas de compilación.

- `const DATA` está entre los comentarios `DATOS: la actualización semanal edita solo este bloque` y `fin de los datos`. La actualización semanal no sale de ahí.
- `DATA.base` alimenta los modelos con `calc` (`dcf`, `defi`, `seg`, `oro`), las calculadoras, el flippening y las cifras `{clave}`. Los modelos con `fijo: [mínimo, central, máximo]` **no** se recalculan.
- `DATA.base` y `DATA.indicadores` repiten algunas cifras (precio, relación con BTC, comisiones, staking) y nada las sincroniza: cambialas juntas.
- Unidades de `base`: `precio` y `btc` en USD; `comEth` en ETH por día, solo de la red principal; `defi`, `seguros` y `oro` en miles de millones de USD; `l2` en millones de USD cada 30 días.
- Las `{clave}` se calculan en el mapa `K`. Funcionan en el HTML fijo de `<main>` y en los textos de `modelos`, `optimistas`, `pesimistas` y `condiciones` (no en títulos). En `novedades`, `agenda`, `indicadores` y `cambios` se verían literales. No las reemplaces por números.
- Los textos de `DATA` se escapan: el HTML adentro no funciona.
- Hay cifras escritas a mano fuera de `DATA` que envejecen, como el −28% frente al costo promedio (`put('kp', …)`) y el 62% sobre el máximo histórico (sección `#flip`, «Los tres caminos»). Si quedan viejas, avisá y proponé el texto corregido.
- `metcalfe` y `relacion` son promedios trimestrales. El archivo público de Coin Metrics termina en mayo de 2026: no empalmes otra fuente sin comprobar que mida lo mismo.

Diseño: hermano de observatoriosingularidad.dev.ar y capitan.dev.ar. Bricolage Grotesque para títulos y Source Sans 3 para texto; secciones alternadas `.noche` y `.luz`, con los colores en variables CSS. Los gráficos SVG se dibujan al ancho real de la pantalla.

## Hechos y juicios

**Hechos: se actualizan sin pedir permiso**, con fecha y fuente: `base`, `indicadores`, `novedades`, `agenda`, `actualizado`, y cifras observadas que quedaron viejas dentro de los textos.

**Juicios: solo con aprobación del autor**: supuestos y rangos de los modelos, límites `lo` y `hi`, puntajes, razonamientos, críticas, argumentos, condiciones y lecturas. Si un dato los pone en duda, proponé qué cambiarías, por qué y con qué fuente. Lo aprobado se anota en `cambios` (`{f, t, x}`, lo más nuevo primero).

## Actualización semanal (lunes)

1. `git pull --ff-only origin main` y leé `DATA` completo.
2. Buscá datos y hechos de los últimos 7 días. Verificá las fechas de actualizaciones de la red en fuentes oficiales: ethereum.org, `ethereum/EIPs` y `ethereum/consensus-specs`.
3. `indicadores`: con un dato nuevo de igual definición y unidad, pasá `v` a `ant` y cargá `v`, `f`, `s` y `url`. Sin dato confiable, dejá el anterior con su fecha. No mezcles red principal con L2; si cambiás de fuente o dos difieren, decilo.
4. `novedades`: de 2 a 5 nuevas, la más reciente primero, máximo 8, sin repetir. `agenda`: solo fechas confirmadas, en hora argentina (`ap: 1` si es aproximada); sacá las pasadas. Las fechas `f` de ambas van en formato ISO.
5. Actualizá `actualizado` («D de mes de AAAA»).
6. Revisá si se cumplió alguna señal (`p` en los argumentos, `h` en las condiciones) o si un indicador cruzó su límite.
7. Verificá, subí y terminá con un resumen: señales y límites cruzados, qué cambió (antes, ahora y fuente), qué quedó sin dato nuevo y propuestas de juicio.

Seguimiento: Glamsterdam se activa el 26 de enero de 2027. Reuní comisiones diarias en ETH desde el 27 de diciembre de 2026 y, con 30 días posteriores, compará antes y después.

## Verificar antes de subir

Con Playwright instalado, desde la raíz del repositorio:

```bash
node - <<'JS'
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const w of [1280, 390]) {
    const p = await b.newPage({viewport: {width: w, height: 800}});
    p.on('pageerror', (e) => { console.log('ERROR', e.message); process.exitCode = 1; });
    await p.goto('file://' + process.cwd() + '/index.html');
    await p.waitForTimeout(1000);
    const r = await p.evaluate(() => ({ancho: document.documentElement.scrollWidth,
      rotos: document.querySelector('main').innerText.match(/\{\w+\}|undefined|NaN/g)}));
    if (r.ancho > w || r.rotos) process.exitCode = 1;
    console.log(w, JSON.stringify(r));
    await p.screenshot({path: `/tmp/radar-${w}.png`, fullPage: true});
  }
  await b.close();
})();
JS
```

Tiene que dar `ancho` igual a la pantalla y `rotos: null`. Mirá las capturas, revisá que los modelos den cifras razonables y confirmá con `git diff` que solo cambió lo previsto. En una actualización semanal, solo `DATA`.

Commit: `Actualización semanal AAAA-MM-DD`. Después del push, comprobá que `git ls-remote origin main` coincida con `git rev-parse HEAD`.
