# Qué queda pendiente

Por orden de importancia.

## 1. Rehacer los 31 tramos mal ubicados

**31 de los 50 tramos del Anexo N°3 están dibujados sobre otra calle**, con 407
cupos existentes en juego. La tabla completa, tramo por tramo, está en
[`tramos-anexo-vs-calle.md`](tramos-anexo-vs-calle.md).

No es un problema de rótulos: el nombre del Anexo tampoco coincide con lo que
dice OpenStreetMap en ese punto. La causa está explicada en los antecedentes:
los trazos nunca se construyeron a partir del Anexo, sólo se pegaron al eje más
cercano.

**Leonardo decidió rehacerlos él mismo, uno por uno**, con el modo «cuadra
entera» del editor. No hay que reubicarlos de forma automática sin pedírselo.

Para eso están, en el plano:

- Los 50 marcados **«por rehacer»**, con distintivo ámbar en la ficha y en la
  conciliación.
- Un contador de avance en la barra de totales: *«N de 50 tramos del Anexo con
  el trazo verificado»*.
- El botón **«Dar por bueno»** para los que ya estaban bien y sólo hay que
  confirmar.

## 2. Edificios reales para todo el recuadro

Hoy hay 622 edificios y cubren sólo el centro; las alturas son estimadas. La
periferia del recuadro está vacía. Se resolvería bajando las huellas de
OpenStreetMap para todo el marco.

## Decisiones ya tomadas que no hay que volver a discutir

| Asunto | Decisión de Leonardo |
|---|---|
| Trazado de un tramo | Cuadra entera con un clic, mostrando las bocacalles |
| Los 50 actuales | Visibles y marcados «por rehacer» |
| Cupos dentro de la cuadra | Lo decide él en cada tramo (centro o esquina) |
| Costados invertidos | Corregidos (tramos 7, 8, 9, 10, 20, 21, 37) |
| Tramos agregados | Suman al total general, no en un grupo aparte |
| Edición de los 50 | Permitida, conservando el trazo original para restaurar |
| Eliminar tramos del Anexo | Permitido. Van a la papelera de Conciliación y se pueden restaurar |
| Calle y tramo de los 50 | Editables; el Anexo original queda en `baseCalle` y `baseSeg` |
| Tonos de interfaz | Tres: claro, medio y oscuro |
| Copia pública | Sin anotaciones de terreno |
