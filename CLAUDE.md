# Catastro de estacionamientos de superficie — Valdivia

Idioma de trabajo: **español**.

Plano tridimensional del centro de Valdivia para el seguimiento técnico de la
concesión de estacionamientos, Propuesta Pública N° 171-2025 (ID 2282-185-LP25).
Leonardo Araya Carrasco es el Inspector Técnico de la concesión, en la Dirección
de Tránsito y Transporte Público de la Municipalidad de Valdivia.

- Sitio publicado: https://leonardo-oficial.github.io/Partking/
- Copia privada con los datos de terreno: https://claude.ai/artifact/U5fq8i7txNiQMFkyED4n1n

## Antes de tocar nada, lee esto

| Archivo | Qué contiene |
|---|---|
| [`docs/antecedentes.md`](docs/antecedentes.md) | Por qué el proyecto es como es: el encargo, el Anexo N°3, los tres intentos de conseguir las calles, el marco, los rótulos, la calzada despejada, los errores que costaron caro |
| [`docs/arquitectura.md`](docs/arquitectura.md) | Cómo está hecho `index.html` por dentro: el objeto de datos, el dibujo, los calzos, el editor, las trampas conocidas |
| [`docs/pendiente.md`](docs/pendiente.md) | Qué falta y qué decisiones ya están tomadas |
| [`docs/tramos-anexo-vs-calle.md`](docs/tramos-anexo-vs-calle.md) | Los 31 tramos mal ubicados, uno por uno |
| `HISTORIAL.md` (rama `claude/dazzling-ptolemy-pq6bfa`) | La conversación completa en la que se construyó todo esto. No está en `main` a propósito: el repositorio es público |

## El proyecto en diez líneas

Un solo archivo, `index.html`, de unos 340 KB. Sin build, sin dependencias, sin
servidor. Lo único externo son las tipografías de Google Fonts. GitHub Pages lo
sirve tal cual: cada commit a `main` redespliega.

Dentro hay tres paneles —mapa, panel de indicadores y tablero de conciliación—,
los 50 tramos del Anexo N°3 con sus cupos, un editor para trazar tramos tomando
una cuadra entera de un clic, y tres tonos de interfaz.

Los datos van todos en un bloque JSON dentro del propio archivo, en una sola
línea de unos 190 KB. **Para tocarlos, usa `herramientas/datos.py`**, que la
saca a un archivo legible y la vuelve a meter sin pérdida.

## Reglas que no se rompen

- **El marco del plano no se mueve.** `lon0 = -73.24425116715318`,
  `lat0 = -39.814382138860466`; x −782…1476,9 m, y −857,1…721,0 m.
- **Las calles son copia literal** de las teselas vectoriales de Esri. No se
  regeneran, no se suavizan, no se interpolan.
- **Nada se dibuja encima de la calzada**: ni edificios ni áreas verdes.
- **Las cifras del Anexo no se tocan.** Viven en `baseExist` y `baseDisc`; la
  columna Δ compara siempre contra ellas. La meta son 675 cupos afectos a cobro.
- **`animTick()` redibuja la escena completa.** No volver a repintar sólo agua y
  calzada: eso borraba los tramos.
- **La copia pública no lleva anotaciones de terreno** —estados, observaciones,
  nombres de trabajadores— y debe seguir sin llevarlas.
- **Los 31 tramos mal ubicados los rehace Leonardo a mano.** No reubicarlos
  automáticamente sin pedírselo.

## Herramientas

```bash
python herramientas/datos.py resumen    # qué hay en los datos
python herramientas/datos.py extraer    # index.html -> datos.json legible
python herramientas/datos.py inyectar   # datos.json -> index.html
python herramientas/pruebas.py          # 10 comprobaciones antes de subir
```

`pruebas.py` necesita Playwright y devuelve código de error si algo falla, así
que sirve tal cual en un gancho de pre-commit.

## Flujo de trabajo

```bash
git pull
# editar index.html
python herramientas/pruebas.py
git add index.html
git commit -m "..."
git push
```

GitHub Pages redespliega solo; se comprueba en la pestaña Actions y se mira la
página con Ctrl+F5 para saltarse la caché.

**No existe un sistema de construcción.** El plano se armó con guiones que
vivían en un entorno temporal ya reciclado. `index.html` es la fuente y se
edita directo.

## Cómo le gusta trabajar a Leonardo

- Respuestas directas y accionables, sin rodeos ni descargos obvios.
- Soluciones sencillas y limpias; nada de complejidad innecesaria.
- Explicar el porqué de las decisiones técnicas, pero sin detenerse en
  fundamentos: maneja programación, control de versiones y desarrollo web.
- Sugerencias de código en línea cuando ya está editando, en vez de regenerar
  el archivo entero.
- Si algo está mal o es una mala idea, decírselo. Prefiere que le discutan a que
  le den la razón.
- Al terminar, proponer el siguiente paso concreto.
