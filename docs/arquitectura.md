# Arquitectura de `index.html`

Un solo archivo de unos 340 KB. Sin build, sin dependencias, sin servidor: se
abre con doble clic. Lo único externo son las tipografías de Google Fonts.
GitHub Pages lo sirve tal cual.

## Orden del archivo

1. **`<style>`** — todas las reglas y las tres paletas.
2. **Marcado** — cabecera, tres paneles y la barra inferior de navegación.
3. **`<script type="application/json" id="D">`** — todos los datos, en una sola
   línea de unos 190 KB.
4. **`<script>`** — el guion completo, dentro de una IIFE.

### Las paletas y el diseño

Tres tonos, todos como variables CSS:

- claro: `:root` (por defecto)
- medio: `:root[data-theme="medio"]`
- oscuro: `:root[data-theme="dark"]`

La paleta es verde gris tonal: cada nivel es un tono del anterior. Además de
los colores de texto y superficie, cada tono define el tratamiento de
«láminas»:

- `--edge` — borde fino de cada elemento.
- `--plate` — lámina sólida corrida detrás de tarjetas y bloques.
- `--plate-2` — lámina de lo que flota sobre el plano (y acento del riel).
- `--rail`, `--rail-ink`, `--head`, `--tile` — riel, cabecera y cifras.

La estructura (riel de navegación a la izquierda, cabecera compacta, plano a
pantalla completa, barra inferior en pantallas angostas) está en la sección
`DISEÑO` al final del `<style>`. No hay desenfoque ni sombras difusas.

El selector está en la cabecera (`#tema`). `ponTema(v)` escribe el atributo
`data-theme`, lo recuerda en `localStorage` bajo `catastro171tema`, y redibuja.
**El lienzo relee los colores en cada repintado**, por eso basta con redibujar:
`colors()` se llama dentro de `renderStatic()` y lee `--s-*`, `--g-*`, `--b-*`,
`--rd*`, `--w*` y los colores de estado.

`DARK` se deduce del brillo de `--s-sky`: si la media de sus canales es menor
que 110, es un tono oscuro. Si se añade una paleta nueva, ese token tiene que
ser coherente con el resto.

## El objeto de datos `D`

```
D.meta    origen, marco y encuadre inicial
D.anexo   los 50 tramos del Anexo N°3        (no se edita)
D.geoms   geometría de cada tramo
D.link    vínculo número de tramo -> fid de geometría
D.city.roads  339 ejes de calle
D.city.vias   313 calles enteras, con sus bocacalles
D.city.b      622 edificios
D.city.grn    30 áreas verdes
D.city.wat    el río, como anillos de multipolígono
```

### `D.meta`

`lon0 = -73.24425116715318`, `lat0 = -39.814382138860466`. Las coordenadas del
modelo son metros planos: `x = (lon-lon0)·MX`, `y = (lat-lat0)·MY`, con
`MX = 111320·cos(lat0)` y `MY = 110540`. `meta.frame` lleva el recuadro en
grados. **El marco no se mueve.**

### `D.city.roads`

Cada eje: `{c, w, L, p, n?, e?, b?, sv?}`

- `c` clase (0 residencial … 3 troncal, 4 peatonal) — decide el grosor en la
  vista lejana.
- `w` ancho de calzada en metros. De ahí sale dónde va la solera y, por tanto,
  dónde se dibujan los calzos: a `w/2 − 1,25` del eje.
- `p` los vértices, en metros del modelo.
- `n` nombre de la calle (de OpenStreetMap).
- `e` máscara de empalmes: bit 1 si la punta inicial toca otra vía, bit 2 la
  final. Sirve para que los cruces se cierren y no queden puntas redondeadas.
- `b` puente. `sv` pasaje o vía de servicio: se dibuja como línea fina, no como
  superficie.

### `D.city.vias`

Las calles enteras, reconstruidas encadenando los trozos que entregan las
teselas. Cada una: `{r, c, cn}`

- `r` la cadena de trozos: pares `[índice en roads, sentido]`. El guion
  reconstruye la polilínea concatenándolos.
- `c` las distancias, a lo largo de esa polilínea, donde la cortan las
  bocacalles. 313 calles, **611 cuadras**.
- `cn` el nombre de la calle que cruza en cada corte, ya en el formato del
  Anexo («Arauco», «Av. Alemania»). Es lo que rellena solo el campo «entre
  calles» al tomar una cuadra.

Dos cruces a menos de 22 m se consideran la misma bocacalle; los pasajes no
cortan cuadra.

### Los tramos en memoria (`M`)

`M` se arma a partir de `D.anexo` y `D.link`. Cada tramo lleva:

- `baseExist`, `baseDisc` — las cifras del Anexo, **inmutables**. La columna Δ
  compara contra ellas.
- `exist`, `disc` — lo constatado en terreno.
- `cobroOv` — si los afectos a cobro no son `exist − disc`, el valor manual.
- `side` — costado: `N`, `S`, `E`, `O` o `ambos`.
- `anc` — de dónde arrancan los cupos: `centro`, `N`, `S`, `E`, `O`.
- `cup` — posiciones de cada cupo cuando se colocaron a mano:
  `[lado, distancia, esDiscapacidad]`. Si falta, se reparten solos.
- `rev` — si el trazo ya fue rehecho y verificado.
- `nuevo` — tramo agregado fuera del Anexo (numerados desde 101).
- `baseCalle`, `baseSeg` — calle y tramo del Anexo. `calle` y `seg` se pueden
  corregir a mano; sólo se guardan si difieren del Anexo.

**Eliminar no destruye.** Cualquier tramo, del Anexo o agregado, se puede
eliminar: `eliminarTramo(t)` lo saca de `M` y lo deja en `ELIM`, con su trazo
intacto en `GBY`. Se guarda como documento con `del:1` y aparece en la papelera
de Conciliación; `restaurarTramo(n)` lo devuelve. Los totales, el plano, la
búsqueda y el panel sólo cuentan lo que está en `M`.

## El dibujo

`Scene(canvas)` hace render 2D con inclinación y perspectiva: `prep()` prepara
la cámara, `P(x,y,z)` proyecta a pantalla, `unproject(sx,sy)` vuelve al terreno.

`renderStatic()` dibuja en este orden: fondo, losa, manzanas, áreas verdes,
agua, **calzada**, edificios y calzos ordenados por profundidad, y el tramo
seleccionado encima.

La calzada se dibuja como **superficie sobre el plano del suelo** —un
cuadrilátero por segmento más los ingletes de los quiebres— y no como línea: así
se escorza igual que las manzanas y los cruces se cierran solos. La solera sale
de perfilar el contorno de esa superficie y rellenarla después. Hay caché
(`RDC`) sobre el estado de cámara, recorte por viewport y un modo de línea para
la vista lejana.

> **`animTick()` redibuja la escena completa.** No repintar sólo agua y calzada:
> eso borraba los tramos (ver antecedentes, punto 7).

## Los calzos de un tramo

`rebuild(t)` recalcula los calzos y la cinta. Un cupo mide 5,2 m, o menos si el
tramo no da para tantos. Dos caminos:

- Si `t.cup` existe, se dibujan en esas posiciones. Si la cantidad ya no
  coincide con `exist`, `cupAjusta()` añade o quita conservando lo colocado, y
  `cupSepara()` garantiza que nada se encime ni se salga.
- Si no, `cupAuto()` los reparte parejo desde donde diga `anc`, con 2 m de
  respeto a la bocacalle.

## El editor

Estado en `ED`. Cuatro modos:

- **`cuadra`** (por defecto) — al pasar el cursor se marcan las bocacalles de la
  calle y se resalta la cuadra; un clic la toma entera. Las flechas la alargan o
  acortan una cuadra por cada extremo.
- **`eje`** — dos clics, inicio y fin, sobre la misma calle.
- **`libre`** — arrastrar vértices; clic sobre la línea añade uno, Alt+clic lo
  quita.
- **`cupos`** — arrastrar cada cupo por el frente del tramo. Topa con sus
  vecinos y con los extremos.

Funciones de entrada: `edAbrir`, `edRender`, `edClick`, `edHover`, `edDown`,
`edGuardar`. El dibujo del trazo en curso está en `paintDraft`.

`window.__catastro` expone `scene`, `ed` y `cupPts` para las pruebas.

## Persistencia

Las confirmaciones son de dos clics dentro de la página, con cuenta regresiva
de 3 segundos (`armado(btn, texto)`):
`confirm()` no existe en el visor de claude.ai, así que no se usa.

`snapshot(t)` arma el documento de un tramo y `applyDoc(d)` lo aplica. En
claude.ai se guarda en la base de datos del artefacto, colección `tramos`; fuera
de ahí cae a `localStorage` bajo `catastro171v1`. En la copia pública siempre es
`localStorage`.

## Invariantes

- El marco no se mueve.
- Las calles son copia literal de Esri; no se redibujan ni se interpolan.
- Nada se dibuja encima de la calzada.
- `baseExist` y `baseDisc` no se tocan.
- Al corregir el trazo de un tramo del Anexo, el original queda en
  `GBY[fid].ptsBase` y se puede restaurar.
- `animTick()` redibuja todo.

## Trampas conocidas

- **La línea de datos de 190 KB.** Cualquier cambio ahí produce un diff
  ilegible. Usa `herramientas/datos.py`.
- **VS Code se pone lento** con ese archivo. La parte editable a mano —CSS y
  marcado— está toda antes de la línea de datos.
- **Caché de GitHub Pages.** Después de desplegar, Ctrl+F5.
