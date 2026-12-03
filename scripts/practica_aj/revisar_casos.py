"""Controles de los casos de una tanda de Evaluación contra el manual (antes de subir).

Uso: python3 scripts/practica_aj/revisar_casos.py lote_aplic9 [lote_det9 ...]
1. Nombres propios de los casos que el manual también usa (en cualquier parte, no solo en la
   sección): los casos deben ser escenarios propios, sin los nombres de los ejemplos del manual.
2. Frases de 5 palabras seguidas que el caso comparte con el manual (pistas de un ejemplo
   copiado). Las frases legales corrientes salen igual: se revisan a mano.
3. Nombres repetidos entre ítems del mismo lote (no es un error, pero conviene variar).
"""
import collections, importlib, os, re, sys, unicodedata
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
manual = open(os.path.join(AQUI, 'generado', 'manual.txt'), encoding='utf-8').read()

def n(s):
    s = unicodedata.normalize('NFD', s.lower())
    return re.sub(r'[^a-z0-9 ]', ' ', ''.join(c for c in s if unicodedata.category(c) != 'Mn'))

COMUNES = set('El La Los Las Un Una Al Del Por Para Con Sin Si Se Su Sus Que En Es No Ni Y O Antes Durante Después Cuando Como Primera Segunda Tercera Hoy Al Ella Él Ellos Pero Además Mientras Desde Hasta Ninguno Ninguna Nadie Todo Toda Cada Esta Este Ese Esa Le Lo Les Otra Otro Ambos Tras Según Luego Entonces Doña Don Señora Señor Fundamente Código Civil Comercio Ley Conservador Corte Suprema Municipalidad Registro Banco Chile Santiago Ñuñoa'.split())
pal_manual = set(re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+\b', manual))
nm = n(manual).split()
cincos = set(' '.join(nm[i:i + 5]) for i in range(len(nm) - 4))

for lote in sys.argv[1:]:
    m = importlib.import_module(lote)
    print(f'== {lote}')
    usos = collections.defaultdict(list)
    for k, it in enumerate(m.ITEMS):
        caso = it['caso']
        nombres = set(re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+\b', caso)) - COMUNES
        for nom in sorted(nombres):
            usos[nom].append(k)
        en_manual = sorted(x for x in nombres if x in pal_manual)
        cw = n(caso).split()
        compartidas = sorted(set(' '.join(cw[i:i + 5]) for i in range(len(cw) - 4)) & cincos)
        if en_manual or compartidas:
            print(f'  ítem {k} ({it["sub"]}): nombres también en el manual {en_manual}; frases {compartidas[:6]}')
    rep = {k: v for k, v in usos.items() if len(v) > 1}
    if rep:
        print('  nombres repetidos entre ítems:', rep)
