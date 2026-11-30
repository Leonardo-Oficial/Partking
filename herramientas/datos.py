#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Saca y mete los datos del plano.

Todo el modelo —calles, cuadras, edificios, río, los 50 tramos del Anexo N°3—
viaja dentro de index.html en una sola línea de JSON de unos 190 KB. Editarla a
mano es imposible y cualquier cambio produce un diff ilegible en Git.

Con esto la sacas a un archivo aparte, la editas con comodidad o con un guion, y
la vuelves a meter:

    python datos.py extraer          # index.html  ->  datos.json
    python datos.py inyectar         # datos.json  ->  index.html
    python datos.py resumen          # qué hay dentro, sin tocar nada

Opcionalmente puedes indicar otras rutas:

    python datos.py extraer ../index.html datos.json
"""
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.normpath(os.path.join(AQUI, '..', 'index.html'))
JSON = os.path.join(AQUI, 'datos.json')
MARCA = re.compile(r'(<script type="application/json" id="D">)(.*?)(</script>)', re.S)


def lee_html(ruta):
    with open(ruta, encoding='utf-8') as f:
        return f.read()


def extraer(html, destino):
    h = lee_html(html)
    m = MARCA.search(h)
    if not m:
        sys.exit('No encontré el bloque de datos en %s' % html)
    d = json.loads(m.group(2))
    with open(destino, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print('%s  ->  %s  (%.0f KB)' % (html, destino, os.path.getsize(destino) / 1024))
    return d


def inyectar(origen, html):
    with open(origen, encoding='utf-8') as f:
        d = json.load(f)                      # si el JSON está roto, falla aquí
    compacto = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    h = lee_html(html)
    if not MARCA.search(h):
        sys.exit('No encontré el bloque de datos en %s' % html)
    # con función de reemplazo, para que las barras del JSON no se interpreten
    nuevo = MARCA.sub(lambda m: m.group(1) + compacto + m.group(3), h, count=1)
    with open(html, 'w', encoding='utf-8') as f:
        f.write(nuevo)
    print('%s  ->  %s  (%.0f KB)' % (origen, html, os.path.getsize(html) / 1024))


def resumen(html):
    h = lee_html(html)
    m = MARCA.search(h)
    if not m:
        sys.exit('No encontré el bloque de datos en %s' % html)
    d = json.loads(m.group(2))
    c = d['city']
    tot = sum(t['exist'] for t in d['anexo'])
    disc = sum(t['disc'] for t in d['anexo'])
    print('Tramos del Anexo N°3 : %d  (%d cupos, %d de discapacidad, %d afectos a cobro)'
          % (len(d['anexo']), tot, disc, tot - disc))
    print('Geometrías           : %d' % len(d['geoms']))
    print('Ejes de calle        : %d' % len(c['roads']))
    print('Calles enteras       : %d  (%d cuadras)'
          % (len(c.get('vias', [])), sum(max(0, len(v.get('c', [])) - 1) for v in c.get('vias', []))))
    print('Edificios            : %d' % len(c['b']))
    print('Áreas verdes         : %d' % len(c['grn']))
    f = d['meta']['frame']
    print('Marco                : lon %.6f…%.6f  lat %.6f…%.6f' % (f[0], f[2], f[1], f[3]))


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('extraer', 'inyectar', 'resumen'):
        print(__doc__)
        sys.exit(1)
    orden = sys.argv[1]
    if orden == 'extraer':
        extraer(sys.argv[2] if len(sys.argv) > 2 else HTML,
                sys.argv[3] if len(sys.argv) > 3 else JSON)
    elif orden == 'inyectar':
        inyectar(sys.argv[2] if len(sys.argv) > 2 else JSON,
                 sys.argv[3] if len(sys.argv) > 3 else HTML)
    else:
        resumen(sys.argv[2] if len(sys.argv) > 2 else HTML)


if __name__ == '__main__':
    main()
