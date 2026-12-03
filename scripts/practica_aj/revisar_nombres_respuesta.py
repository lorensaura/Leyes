"""Control: nombres propios que aparecen en la respuesta modelo (o en las opciones y sus
explicaciones, en MC) pero no en el caso ni en el enunciado. Detecta nombres que quedaron sin
cambiar cuando se renombró a una persona del caso.

Uso: python3 scripts/practica_aj/revisar_nombres_respuesta.py lote_aplic10 [lote_det10 ...]
"""
import importlib, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

# Palabras con mayúscula que no son nombres de personas del caso
COMUNES = set('''El La Los Las Un Una Al Del Por Para Con Sin Si Se Su Sus Que En Es No Ni Y O Sí
Antes Durante Después Cuando Como Primero Segundo Tercero Cuarto Hay Pero Además Aquí Así Ahí Ese Esa
Esto Este Esta Eso Ello Ella Él Ellos Ellas Lo Le Les Mientras Desde Hasta Ninguno Ninguna Nadie Todo
Toda Cada Otra Otro Ambos Ambas Tras Según Luego Entonces Doña Don Código Civil Comercio Ley Corte
Suprema Conservador Bienes Raíces Mensaje Derecho Estado Chile CORRECTO Incorrecto Llega Lo Por
Tampoco También Incluso Recién Solo Sólo Pues Porque Aunque Frente Sobre Entre Respecto Distinto
Para Mensaje Proyecto Inédito Napoleón Code Corte Procedimiento Penal Tributario Fundamente Es Son
Tiene Puede Pueden Debe Deben Hubo Hace Fue Era Será Sea Ni Nada Nunca Siempre Quien Quienes
Declarada Declarado Aplicado Vencido Meses Años Hoy Lugar Uno Dos Tres Cuatro Cinco Seis
Banco Cooperativa SpA Ltda Total Hogar Sur Ruedas Transportes Llanquihue Pacífico Austral Espiga
Trigal Panadería Editorial Primera Segunda Tercera Cuarta Diez Treinta Mientras Contrato Cámara
Simulación Nulidad Inexistencia Conversión Interposición Reserva Formal Material Legal Absoluta
Relativa Legal Juez Juzgado Notaría Notario Ministerio Público Fisco República Corte Apelaciones
'''.split())


VOCAB = set(re.findall(r'\b[a-záéíóúñ]+\b', open(os.path.join(AQUI, 'generado', 'manual.txt'), encoding='utf-8').read()))


def nombres(t):
    return set(re.findall(r'\b[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+\b', t))


for lote in sys.argv[1:]:
    m = importlib.import_module(lote)
    for k, it in enumerate(m.ITEMS):
        base = nombres(it.get('caso', '') + ' ' + it['enunciado'])
        if 'opciones' in it:
            resto = ' '.join(t + ' ' + r for t, r in it['opciones'])
        else:
            resto = it['respuesta'] + ' ' + ' '.join(e[0] + ' ' + e[2] for e in it['elementos'])
        # solo palabras con mayúscula que no van al inicio de oración
        # una palabra con mayúscula cuya forma en minúscula se usa en el manual es una palabra común
        sospechosos = {w for w in nombres(resto) if w.lower() not in VOCAB}
        raros = sorted(w for w in sospechosos - base - COMUNES)
        if raros:
            print(f'{lote}[{k}] {it["sub"]}: {raros}')
