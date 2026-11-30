# Herramientas

Dos guiones para trabajar sobre `index.html` sin pelearse con él. Ambos usan
sólo la biblioteca estándar de Python, salvo las pruebas, que necesitan
Playwright.

## `datos.py` — sacar y meter los datos

El modelo completo —339 ejes de calle, 313 calles con sus 611 cuadras, los 50
tramos del Anexo N°3, 622 edificios, el río— viaja dentro de `index.html` en
una sola línea de JSON de unos 190 KB. Editarla a mano no se puede, y cualquier
cambio ahí produce un diff ilegible en Git.

```bash
python datos.py resumen      # qué hay dentro, sin tocar nada
python datos.py extraer      # index.html  ->  datos.json  (legible, indentado)
python datos.py inyectar     # datos.json  ->  index.html  (vuelve a compactar)
```

La ida y vuelta es exacta: extraer e inyectar sin cambiar nada deja el archivo
byte a byte igual. Así puedes editar los datos con un guion, revisarlos en
condiciones, y recién entonces devolverlos al HTML.

`datos.json` viene incluido como referencia: es el estado actual del modelo.

### Qué hay en los datos

- `meta` — origen y marco. `lon0 = -73.24425116715318`,
  `lat0 = -39.814382138860466`; metros con `MX = 111320·cos(lat0)`, `MY = 110540`.
  **El marco no se mueve.**
- `anexo` — los 50 tramos del Anexo N°3 tal como están en las bases. No se edita.
- `geoms` / `link` — la geometría de cada tramo y su vínculo con el Anexo.
- `city.roads` — los ejes de calle, copia literal de las teselas de Esri.
- `city.vias` — las calles enteras: qué trozos las componen (`r`), dónde están
  sus bocacalles (`c`) y qué calle cruza en cada una (`cn`).
- `city.b`, `city.grn`, `city.wat` — edificios, áreas verdes y río.

## `pruebas.py` — comprobar antes de subir

```bash
pip install playwright
python -m playwright install chromium
python pruebas.py
```

Abre el plano en un navegador sin ventana y comprueba diez cosas: que carga sin
errores de guion, que los datos están completos, que el contador de cupos
afectos a cobro sigue cuadrando en 675, que están los tres tonos, que el editor
de tramos abre en modo cuadra y cierra, y que el render no se ha degradado.
Devuelve código de salida distinto de cero si algo falla, así que sirve tal cual
en un gancho de pre-commit o en una acción de GitHub.

Pásalo siempre después de tocar el HTML. Es la red que evita subir una página
rota a Pages.
