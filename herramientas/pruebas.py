#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comprobación automática del plano, antes de hacer commit.

Abre index.html en un navegador sin ventana y verifica que carga sin errores,
que los datos están completos, que el editor funciona y que el render no se ha
degradado.

    pip install playwright
    python -m playwright install chromium
    python pruebas.py                # usa ../index.html
    python pruebas.py ruta/al/index.html
"""
import json
import os
import pathlib
import re
import sys

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit('Falta Playwright:  pip install playwright && python -m playwright install chromium')

AQUI = os.path.dirname(os.path.abspath(__file__))
HTML = sys.argv[1] if len(sys.argv) > 1 else os.path.normpath(os.path.join(AQUI, '..', 'index.html'))

ok = []


def paso(nombre, cond, extra=''):
    ok.append(bool(cond))
    print(('  OK    ' if cond else '  FALLA ') + nombre + (('  ' + str(extra)) if extra else ''))


src = pathlib.Path(HTML).resolve()
if not src.exists():
    sys.exit('No existe %s' % src)

# el navegador necesita saber que es UTF-8 al abrir un archivo local
tmp = src.with_name('_prueba_' + src.name)
tmp.write_text('<meta charset="utf-8">\n' + src.read_text(encoding='utf-8'), encoding='utf-8')

errores = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={'width': 1400, 'height': 980})
        pg.on('pageerror', lambda e: errores.append('pageerror: ' + str(e)))
        pg.on('console', lambda m: errores.append('console: ' + m.text)
              if m.type == 'error' and 'net::' not in m.text else None)
        pg.goto('file://' + str(tmp))
        pg.wait_for_timeout(2000)

        paso('la página carga sin errores de guion', not errores, errores[:2])

        d = pg.evaluate("()=>{const D=JSON.parse(document.getElementById('D').textContent);"
                        "return {anexo:D.anexo.length, geoms:D.geoms.length,"
                        " roads:D.city.roads.length, vias:(D.city.vias||[]).length,"
                        " edif:D.city.b.length};}")
        paso('los 50 tramos del Anexo están', d['anexo'] == 50, d['anexo'])
        paso('las calles están completas', d['roads'] >= 330 and d['vias'] >= 300,
             '%d ejes, %d calles enteras' % (d['roads'], d['vias']))
        paso('los edificios están', d['edif'] > 500, d['edif'])

        cobro = pg.inner_text('#liveCobro')
        paso('el contador de cupos afectos a cobro cuadra', cobro.strip() == '675', cobro)

        paso('los tres tonos están disponibles',
             pg.evaluate("()=>document.querySelectorAll('#tema [data-tema]').length") == 3)

        pg.click('#edNew')
        pg.wait_for_timeout(400)
        paso('el editor de tramos abre', pg.is_visible('#ed'))
        paso('abre en modo cuadra entera',
             pg.get_attribute('[data-ed="cuadra"]', 'aria-pressed') == 'true')
        pg.click('#edNo')
        pg.wait_for_timeout(200)
        paso('el editor cierra', not pg.is_visible('#ed'))

        ms = pg.evaluate("()=>{const s=window.__catastro.scene;const t=performance.now();"
                         "for(let i=0;i<10;i++)s.draw();return (performance.now()-t)/10;}")
        paso('el render se mantiene rápido', ms < 25, '%.1f ms por cuadro' % ms)
        b.close()
finally:
    try:
        tmp.unlink()
    except OSError:
        pass

print('\nerrores de consola: %s' % (errores[:4] or 'ninguno'))
mal = ok.count(False)
print('resultado: %d de %d comprobaciones correctas' % (len(ok) - mal, len(ok)))
sys.exit(1 if mal else 0)
