# Ethereum Radar

Observatorio semanal de valuación de Ethereum: siete modelos con su razonamiento y su crítica, argumentos optimistas y pesimistas, la evolución de cada dato y las condiciones para que ETH supere a Bitcoin. Se puede leer en dos niveles, básico y especializado.

Autor: Cachafaz. Hecho en Buenos Aires, Argentina.

Publicado en https://ethereumradar.dev.ar con GitHub Pages. Todos los datos de la página están en el bloque `const DATA` de `index.html`.

## Actualización semanal

- Se edita solo el bloque entre `DATOS: la actualización semanal edita solo este bloque` y `fin de los datos`.
- `base` alimenta los modelos automáticos, el flujo descontado, las calculadoras y el flippening: al cambiarla se recalcula todo, incluso las cifras del texto escritas como `{clave}`.
- En `tendencias`, el dato nuevo se agrega al final de la historia `h`, con su fecha y su fuente. Si no hay dato nuevo, no se toca nada.
- Un texto puede ser igual para los dos niveles o llevar dos versiones: `['básico', 'especializado']`.
- Los supuestos, los puntajes, los argumentos y las condiciones son juicios: se cambian solo con revisión humana y se anotan en `CAMBIOS.md`.

Las estadísticas de los textos se pueden recalcular con `calculos/estadisticas.py`, y la página se prueba con `node pruebas/pagina.js`.

La guía completa está en `CLAUDE.md`. Las tipografías de `fuentes/` tienen licencia SIL Open Font License 1.1.

No es asesoramiento financiero.
