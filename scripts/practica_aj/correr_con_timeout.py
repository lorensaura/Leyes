"""Corre un script de esta carpeta con un tiempo límite de 60 s por conexión a Airtable.

Uso: python3 scripts/practica_aj/correr_con_timeout.py subir_eval.py lote_aplic9 [--subir]
Sirve cuando subir_eval.py se queda colgado esperando a Airtable (ver
docs/preguntas-acto-juridico.md, "Ojo técnico").
"""
import os, runpy, socket, sys
socket.setdefaulttimeout(60)
AQUI = os.path.dirname(os.path.abspath(__file__))
script = os.path.join(AQUI, sys.argv[1])
sys.argv = [script] + sys.argv[2:]
sys.path.insert(0, AQUI)
runpy.run_path(script, run_name='__main__')
