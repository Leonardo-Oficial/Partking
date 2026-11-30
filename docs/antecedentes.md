# Antecedentes del proyecto

Por qué este plano existe, cómo se llegó a él y qué se descartó por el camino.
Está escrito para que alguien que abra el repositorio por primera vez entienda
las decisiones sin tener que deducirlas del código.

---

## 1. El encargo

Leonardo Araya Carrasco es **Inspector Técnico de Concesión** de la Propuesta
Pública N° 171-2025 (ID 2282-185-LP25), «Concesión de Estacionamientos de
Superficie» de la Ilustre Municipalidad de Valdivia, en la Dirección de Tránsito
y Transporte Público.

Su trabajo es fiscalizar que la concesionaria cumpla: que los cupos existan,
que estén donde el contrato dice, que los que no corresponde cobrar no se
cobren, y que lo que observa en terreno quede registrado y cuadre con el
documento.

El plano nació para sostener ese trabajo: ver la ciudad, ver dónde está cada
tramo, y cuadrar lo que hay en calle contra lo que dice el papel.

## 2. El documento de referencia: el Anexo N°3

El **Anexo N°3** de las bases, «Cupos de estacionamientos en concesión», lista
**50 tramos**. Cada uno tiene calle, el tramo entre dos calles, el costado, y
tres cifras:

| | |
|---|---:|
| Cupos existentes | 713 |
| De discapacidad o reservados | 38 |
| Afectos a cobro | 675 |

La cifra de **675** es la del artículo 2° de la Ordenanza D.E. N° 8151-2025. Es
la meta contra la que el plano cuadra todo. El Anexo no se edita nunca: sus
cifras viven en `baseExist` y `baseDisc` y la columna Δ compara siempre contra
ellas.

Un **tramo**, en este contexto, es el frente de estacionamiento de **una cuadra,
de una calle, por un costado** — de bocacalle a bocacalle. Esa es la unidad. No
es un pedazo de calle arbitrario.

## 3. Cómo se consiguieron las calles (tres intentos)

Esta es la parte que más vueltas dio, y conviene conocerla para no repetirla.

**Primer intento: calcar desde una imagen.** Se tomó una captura del mapa y se
trazaron las calles siguiendo los píxeles claros, con esqueletización. Salió mal
y no por falta de afinado: los rótulos de calle y los iconos **tapan la
calzada** en la imagen, así que donde decía «Puente Pedro de Valdivia»
simplemente no había píxeles que seguir. De ahí las calles entrecortadas, las
puntas redondeadas y el puente partido en dos que Leonardo reportó una y otra
vez. Era leer una fotografía de un documento en vez de pedir el documento.

**Segundo intento: OpenStreetMap.** Ya eran datos y no píxeles, y mejoró mucho.
Pero era *otro* mapa: parecido, no idéntico al que Leonardo tenía de referencia.
Nunca iba a coincidir al 100 %.

**Tercero, el que quedó: copiar las teselas vectoriales de Esri.** El visor de
ArcGIS no dibuja una imagen: pide teselas vectoriales al servicio de Esri y
traza las líneas que vienen dentro. Se fue a ese servicio
(`World_Basemap_v2`, capas `Road` y `Road tunnel`, nivel 17, 80 teselas sobre el
recuadro), se decodificó el formato Mapbox Vector Tile, se recosieron los cortes
de tesela y se tradujeron las coordenadas. **339 ejes, 51,7 km, vértice a
vértice.**

> **Regla que se deriva de esto:** las calles son copia literal de la
> cartografía. No se regeneran, no se suavizan, no se «mejoran». Si algo hay que
> corregir en el trazado, se vuelve a la fuente.

**Verificación entre fuentes:** 90,4 % de los ejes del plano tienen respaldo en
OpenStreetMap, y 91,1 % de las vías de OSM están en el plano (tolerancia 12 m).
Lo que falta en el plano son pasajes de servicio y el Paseo Costanera, que es
peatonal. Ningún eje es inventado.

## 4. El marco

Leonardo entregó una captura de referencia y pidió que el plano llegara
exactamente hasta sus límites, ni más ni menos. Se registró esa captura contra
el modelo por correlación: **1,85 m por píxel**. El marco resultante es fijo:

```
x −782 … 1476,9 m        lon −73,253396 … −73,226979
y −857,1 … 721,0 m       lat −39,822136 … −39,807860
origen  lon0 = −73,24425116715318   lat0 = −39,814382138860466
metros: MX = 111320·cos(lat0),  MY = 110540
```

> **El marco no se mueve.** Todo lo demás —tramos, edificios, río— está
> calculado contra ese origen.

El desplazamiento residual medido entre la red de calles y la captura de
referencia es de 1 píxel, 1,9 m.

![Ejes del plano sobre la captura de referencia](imagenes/verificacion-calles-arcgis.png)
*En rojo los ejes del plano, sobre la captura de referencia de Leonardo.*

## 5. Los rótulos de calle vienen de OpenStreetMap, no de Esri

Al cruzar las dos fuentes apareció que **los nombres de Esri en el centro de
Valdivia están corridos**: llama «Esmeralda» a Caupolicán, «Carlos Anwandter» a
Camilo Henríquez. Se puso a las dos fuentes a competir contra el Anexo, que es
la autoridad: donde discrepan, **OSM acierta 3 veces y Esri ninguna**.

Se corrigieron 58 rótulos y se pusieron 7 nombres nuevos. En 178 ejes OSM no
tiene par fiable y se conserva el nombre de Esri. También se arreglaron errores
de transcripción de Esri: Elisa **Brochelle** → Elisa **Prochelle**,
**Octtinger** → **Oettinger**, Pérez Rosales → **Vicente** Pérez Rosales,
Armando Philippi → **Phillippi**, Docmac → **Docmak**.

> **Trazado de Esri, rótulos de OSM.** Esa es la combinación.

## 6. En una calle real no hay nada encima

Leonardo pidió que la calzada quedara despejada, «ponte en el supuesto de la
realidad». Antes, **269 de 659 edificios pisaban la calzada** y tapaban el 6,9 %
de su superficie: eran bodegas y cobertizos de OSM plantados donde ahora corre
el eje de Esri.

- 35 edificios que caían enteros dentro de la vía se descartaron.
- 267 se recortaron en la solera, respetando 1 m de vereda.
- 18 áreas verdes recortadas; 2 edificios dentro del río, fuera.
- Quedan **622 edificios, 30 áreas verdes y 30 m² residuales** sobre la
  calzada: 0,007 %, contra 3,13 ha antes.

![Antes y después de despejar la calzada](imagenes/calzada-despejada.png)

Medición de contexto: el corredor entre fachadas enfrentadas es de 13 m de
mediana, contra 9,5 m de calzada residencial en el modelo. Son veredas de
1,75 m por lado, estrechas pero reales. **Los anchos por clase son correctos.**

## 7. Un error que costó caro: los tramos invisibles

Durante un tiempo los tramos sólo se veían al mover o acercar el plano, y
desaparecían solos. La causa: el destello del río repintaba agua y calzada cada
~90 ms por encima de lo ya dibujado, y como los calzos van a `rw/2 − 1,25` del
eje —dentro del ancho de la calzada— cada fotograma los borraba. Se perdía el
**100 %** de los tramos a escala ciudad y media.

Ahora `animTick()` **redibuja la escena completa** (1,7–2,0 ms). Hay una guarda:
si un fotograma pasara de 26 ms cuatro veces seguidas, se detiene la animación
del río antes que perder fluidez.

> **No volver al atajo de repintar sólo agua y calzada.**

## 8. Los 50 tramos: el problema de fondo

Leonardo preguntó por qué unos tramos estaban bien y otros mal, y cuál era el
criterio. La respuesta honesta es que **no hubo criterio**.

Los 50 trazos se dibujaron al principio, cuando el mapa todavía era aproximado,
y cada vez que mejoró la red de calles se volvieron a pegar al **eje más
cercano**. Ese fue el único criterio aplicado: proximidad. Ni el nombre de la
calle del Anexo, ni el «entre calles», ni el costado entraron nunca como dato de
entrada. Por eso el resultado es una lotería.

Medido contra las cuadras reales: la mediana cubre el 95 % de su cuadra, pero
**tres cubren menos de la mitad** —el tramo 2 son 15 m sobre una cuadra de 78— y
**diez se pasan de largo**, el peor con 313 m sobre una cuadra de 119.

Y lo más grave: **31 de los 50 están dibujados sobre otra calle**, con 407 cupos
existentes en juego. La tabla completa está en
[`tramos-anexo-vs-calle.md`](tramos-anexo-vs-calle.md).

Se corrigieron además **7 tramos con el costado invertido**: los números 7, 8,
9, 10, 20, 21 y 37 decían «costado oeste» en el texto del Anexo y estaban
guardados como este.

**Leonardo decidió rehacerlos él mismo, uno por uno.** No hay que reubicarlos de
forma automática sin pedírselo.

## 9. El editor, y las decisiones que lo definieron

El editor se construyó sobre cuatro decisiones que tomó Leonardo explícitamente:

| Pregunta | Su decisión |
|---|---|
| ¿Cómo trazar un tramo? | Cuadra entera con un clic, **y mostrando las bocacalles** |
| ¿Qué hacer con los 50 actuales? | Dejarlos visibles, marcados **«por rehacer»** |
| ¿Dónde van los cupos en la cuadra? | **Que lo decida él en cada tramo** |
| ¿Los 7 costados invertidos? | **Corregirlos** |

Más tarde pidió poder **mover cada cupo** dentro del tramo, «repartidos tal cual
como son en la vida real», con dos condiciones: que no se encimen y que sólo
afecte al tramo en cuestión. Ambas están implementadas y comprobadas: al
arrastrar un cupo contra su vecino topa exactamente a la distancia de un cupo
(5,20 m) y no salta por encima.

También pidió **tres tonos** de interfaz: claro, oscuro, y uno medio «con tonos
oscuros y no tan claros». Medido sobre el mismo encuadre, el brillo del plano
queda en 220, 72 y 33 sobre 255.

![Modo cuadra, con las bocacalles marcadas](imagenes/editor-cuadra.png)
*Al pasar el cursor se marcan las bocacalles y se resalta la cuadra.*

![Cupos repartidos a mano](imagenes/cupos-movibles.png)
*Siete cupos colocados a mano; el azul es el de discapacidad.*

![Los tres tonos](imagenes/tres-tonos.png)

**Qué tan bien funciona el modo cuadra:** 46 de los 50 tramos del Anexo se
reproducen con dos clics, con error medio de 0,18 m. Los 4 restantes caen donde
el plano tiene la calle cortada; el editor lo avisa.

## 10. Dónde vive cada cosa

- **Trabajo real de fiscalización:** el artefacto privado en claude.ai,
  `https://claude.ai/artifact/U5fq8i7txNiQMFkyED4n1n`. Ahí están las anotaciones
  de terreno y ahí se guarda en la nube, en la base de datos del artefacto.
- **Copia pública:** este repositorio, servido por GitHub Pages en
  `https://leonardo-oficial.github.io/Partking/`. **No lleva anotaciones de
  terreno** —estados, observaciones, nombres de trabajadores— y debe seguir sin
  llevarlas. Fuera de claude.ai el guardado cae a `localStorage` del navegador.

## 11. El andamiaje ya no existe

El plano se construyó con una cadena de guiones de Python que bajaban las
teselas, encajaban los tramos, recortaban los edificios y ensamblaban el HTML
por etapas. Vivían en un entorno temporal que se recicló.

**`index.html` es la fuente.** Se edita directo. Si alguna vez hiciera falta
rehacer los datos desde la cartografía original, habría que rehacer ese trabajo.
Para editar los datos sin pelearse con la línea de 190 KB está
`herramientas/datos.py`.

## 12. Atribución

- Calles y avenidas: mapa base mundial de Esri (`World_Basemap_v2`).
- Rótulos de calle, río y áreas verdes: © colaboradores de OpenStreetMap.
- Cupos por tramo: Anexo N°3 de las bases de la Propuesta Pública N° 171-2025,
  documento público de la licitación.
- Edificios: huellas de OpenStreetMap, alturas estimadas.
