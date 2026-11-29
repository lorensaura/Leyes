# Evaluación de Acto Jurídico, tanda 8: las tres preguntas de Discriminación MC del borrador del
# 2026-10-07, todas de clasificaciones (aj-mc-001, principales y accesorios; aj-mc-002,
# unilaterales y bilaterales; aj-mc-003, gratuitos y onerosos), reescritas con el formato actual:
# opciones "Conclusión: razón", una semi correcta (antes 001 y 003 no la tenían y la correcta se
# adivinaba por descarte), sin comillas simples. Además: el caso de 002 era el ejemplo del manual
# (las hermanas que venden juntas) con otros nombres, y se cambió por otra estructura (varios
# compradores que contratan un servicio); el de 003 decía cuánto podía pagar Tadeo si Aurora vivía
# poco o mucho, que es la calificación que la alumna debe hacer, y se quitó. Se cargan con
# subir_eval.py lote_mc9p --actualizar (conservan su id); los casos de 002 y 003 se parchan antes
# en Airtable por su id. La posición de la correcta se reparte junto con lote_mc9.py.
TABLA = 'Discriminación MC'
PREFIJO = 'aj-mc'

SEMI = 'Incorrecto. Llega a la conclusión correcta por una razón equivocada: '

ITEMS = [
 dict(sub='T05.10',
  caso='Pedro se obliga frente al Banco Andino a pagar la deuda que Juan mantiene con este, en caso de que Juan no cumpla. Pedro no recibe nada a cambio por asumir este compromiso.',
  enunciado='¿Cómo se clasifica, dentro de la distinción entre actos principales y accesorios, el compromiso que asume Pedro?',
  opciones=[
   ('Accesorio de garantía: asegura el cumplimiento de la deuda de Juan.',
    'CORRECTO. El art. 46 llama cauciones a los actos accesorios que aseguran el cumplimiento de una obligación principal, como la fianza. El compromiso de Pedro no subsiste sin la deuda de Juan y está destinado a garantizar que se cumpla.'),
   ('Accesorio de garantía: Pedro no recibe nada a cambio de obligarse.',
    SEMI + 'que Pedro no reciba nada lo hace un acto gratuito, que es otra clasificación. Es accesorio de garantía porque asegura el cumplimiento de la deuda de Juan.'),
   ('Accesorio dependiente: su eficacia está subordinada a la deuda de Juan.',
    'Incorrecto. Los dependientes están subordinados a otro acto sin cumplir una función de garantía, como las capitulaciones matrimoniales. El de Pedro sí garantiza el cumplimiento.'),
   ('Principal: Pedro se obliga directamente y por sí frente al banco.',
    'Incorrecto. Obligarse directamente frente al banco no hace al acto independiente: el compromiso de Pedro solo tiene sentido si existe la deuda de Juan.')],
  correcta='A',
  articulos='46',
  objetivo='Evaluar si el alumno distingue, dentro de los actos accesorios, la categoría de garantía (caución) de la de dependientes, y evita confundir la clasificación principal/accesorio con la de gratuito/oneroso.',
  respaldo=['I.8.10']),

 dict(sub='T05.01',
  caso='Cuatro amigos de Osorno contratan juntos con una agencia de turismo un viaje a Isla de Pascua: ellos se obligan a pagar el precio total, y la agencia, a organizar el viaje. Firman el contrato los cuatro amigos y la gerenta de la agencia.',
  enunciado='¿Cómo se clasifica este acto según el número de partes que deben manifestar su voluntad para formarlo?',
  opciones=[
   ('Bilateral: hay dos centros de interés, los viajeros y la agencia.',
    'CORRECTO. La clasificación mira cuántas partes, no cuántas personas, deben manifestar su voluntad. Una parte puede estar compuesta por varias personas que comparten un mismo centro de interés (art. 1438): los cuatro amigos forman una sola parte, y la agencia, la otra.'),
   ('Bilateral: ambas partes quedan obligadas, cada una en favor de la otra.',
    SEMI + 'que ambas partes queden obligadas hace al contrato bilateral en el sentido del art. 1439, que es otra clasificación. El acto es bilateral porque se forma con la voluntad de dos partes.'),
   ('Plurilateral: se necesita la voluntad de cinco personas distintas.',
    'Incorrecto. Confunde partes con personas: hay cinco firmantes, pero los cuatro amigos comparten un mismo centro de interés y forman una sola parte.'),
   ('Unilateral complejo: varias personas manifiestan una misma voluntad.',
    'Incorrecto. Los amigos sí manifiestan juntos una misma voluntad, pero eso solo describe a una de las partes: el acto necesita además la voluntad de la agencia para formarse.')],
  correcta='A',
  articulos='1438, 1439',
  objetivo='Evaluar si el alumno clasifica el acto por número de partes (centro de interés) y no por número de personas, y si evita mezclar esa clasificación con la del art. 1439.',
  respaldo=['I.8.1']),

 dict(sub='T05.03',
  caso='Aurora, de 78 años, transfiere a su sobrino Tadeo la propiedad de un departamento. A cambio, Tadeo se obliga a pagarle una pensión de $500.000 mensuales mientras ella viva.',
  enunciado='¿Cómo se clasifica este acto, atendiendo al beneficio que reciben las partes?',
  opciones=[
   ('Oneroso aleatorio: el equivalente depende de cuánto viva Aurora.',
    'CORRECTO. Ambas partes se benefician y se gravan recíprocamente (art. 1440), pero el equivalente de lo que cada una recibe depende de un hecho incierto, la duración de la vida de Aurora. Es la estructura de la renta vitalicia, ejemplo de acto aleatorio.'),
   ('Oneroso aleatorio: Tadeo no sabe cuánto vale el departamento.',
    SEMI + 'el valor del departamento se puede tasar. Lo incierto es cuánto tiempo pagará Tadeo la pensión, porque depende de la vida de Aurora.'),
   ('Oneroso conmutativo: cada parte da algo a cambio de lo que recibe.',
    'Incorrecto. Acierta en que es oneroso, pero en el acto conmutativo la ventaja se mira como equivalente a lo entregado. Aquí el equivalente depende de un hecho incierto.'),
   ('Gratuito: Aurora transfiere un bien de alto valor a un familiar.',
    'Incorrecto. En el acto gratuito solo una parte recibe una ventaja sin dar nada a cambio; aquí Tadeo también se grava, al obligarse a pagar la pensión (art. 1440).')],
  correcta='A',
  articulos='1440',
  objetivo='Evaluar si el alumno distingue gratuito de oneroso por el beneficio de ambas partes, y dentro de lo oneroso, conmutativo de aleatorio según si el equivalente depende de un hecho incierto.',
  respaldo=['I.8.3']),
]

# Misma rotación de la semi correcta que lote_mc9.py.
for _n, _it in enumerate(ITEMS):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _k = (_n * 2) % 3
    _ops = _ops[_k:] + _ops[:_k]
    _ops.insert(_i, _ok)
    _it['opciones'] = _ops

# Con lote_mc9.py (5 A, 5 B, 4 C, 5 D), la tanda queda con 6, 5, 5 y 6.
POSICION = 'CAD'
assert len(POSICION) == len(ITEMS)
for _it, _destino in zip(ITEMS, POSICION):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _ops.insert('ABCD'.index(_destino), _ok)
    _it['opciones'], _it['correcta'] = _ops, _destino

INFORME = dict(titulo='Discriminación MC · Tanda 8: preguntas del borrador reescritas', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
