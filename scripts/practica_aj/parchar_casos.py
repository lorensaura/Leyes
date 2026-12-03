"""Parcha en Airtable el caso y el enunciado de ítems ya cargados, por id, tomándolos del lote.

Uso: python3 scripts/practica_aj/correr_con_timeout.py parchar_casos.py lote_mc10 205 aj-mc-205 aj-mc-206 ...
(205 = número del primer id del lote; los ids son correlativos en el orden de ITEMS).
Sirve antes de `subir_eval.py lote_x --actualizar`, que reconoce los ítems por caso + enunciado:
si el caso cambió, primero se parcha aquí y después se actualiza el resto de los campos.
No usa generado/filas_<lote>.json: subir_eval.py sin opciones lo reescribe con ids nuevos.
"""
import importlib, os, sys, urllib.parse
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from airtable_aj import req, todos, BASES_EVAL  # noqa: E402

lote, primero, ids = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
m = importlib.import_module(lote)
por_id = {f'{m.PREFIJO}-{primero + k:03d}': it for k, it in enumerate(m.ITEMS)}
for b in BASES_EVAL.values():
    for r in todos(m.TABLA, b):
        i = r['fields'].get('id')
        if i in ids:
            it = por_id[i]
            req('PATCH', f'https://api.airtable.com/v0/{b}/{urllib.parse.quote(m.TABLA)}',
                {'records': [{'id': r['id'], 'fields': {'caso': it['caso'], 'enunciado': it['enunciado']}}]})
            print('parchado', i)
            ids.remove(i)
print('no encontrados:', ids or 'ninguno')
