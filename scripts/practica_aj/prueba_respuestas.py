"""Prueba propia de una tanda: cuántos elementos obtiene una respuesta, con la corrección de la app.

Uso: python3 scripts/practica_aj/prueba_respuestas.py pruebas_tanda9
El módulo de pruebas define PRUEBAS = [(lote, indice_item, 'bien' | 'mal', 'texto'), ...].
Una respuesta 'bien' (correcta, con palabras propias) debería obtener al menos 2 elementos (con 2
de 3 la app repregunta); una 'mal' (equivocada, con el vocabulario del tema) debería obtener 1 o
ninguno. Imprime las que no cumplen.
"""
import importlib, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(os.path.dirname(AQUI)))
from prueba_correccion_flexible import flexible  # noqa: E402

pr = importlib.import_module(sys.argv[1]).PRUEBAS
fallas = 0
for lote, k, tipo, texto in pr:
    it = importlib.import_module(lote).ITEMS[k]
    obt = [any(flexible(kw, texto) for kw in kws) for _, kws, _ in it['elementos']]
    n, tot = sum(obt), len(obt)
    ok = n >= tot - 1 if tipo == 'bien' else n <= 1
    if not ok:
        fallas += 1
    marca = 'ok ' if ok else 'MAL'
    print(f'{marca} {lote}[{k}] {it["sub"]} {tipo}: {n}/{tot} {obt}')
print('fallas:', fallas)
