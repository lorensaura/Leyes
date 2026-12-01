# Evaluación de Acto Jurídico, tanda 7: las dos preguntas de Detección de error del borrador del
# 2026-10-07 que caen en los temas de esta tanda (aj-det-001, acto y negocio jurídico, y aj-det-003,
# requisitos de existencia y de validez), reescritas con los criterios actuales. Se cargan con
# subir_eval.py lote_det7p --actualizar (conservan su id). El caso y el enunciado de aj-det-001
# cambiaron (tenía un solo error, comillas simples y un enunciado distinto del de los demás), así
# que primero se parcharon esos textos en Airtable por su id.
TABLA = 'Detección de error'
PREFIJO = 'aj-det'

ENUN = 'Identifique y corrija los errores de este razonamiento.'

ITEMS = [
 dict(sub='T01.3',
  caso='Un alumno escribe: "En Chile la doctrina y los tribunales distinguen dos categorías: el negocio jurídico es aquel cuyos efectos son los que quiso su autor, y el acto jurídico en sentido estricto es aquel cuyos efectos los fija siempre, con total exactitud, la voluntad de las partes."',
  enunciado=ENUN,
  respuesta='Hay dos errores.\n\nPrimero, en Chile esa distinción no existe: acto jurídico y negocio jurídico se usan, sin mayor rigor, como sinónimos, y las mismas reglas rigen para todos.\n\nSegundo, el alumno describe mal el acto jurídico en sentido estricto. Para esa doctrina, en él los efectos no siempre van de la mano de lo querido, y a veces son del todo ajenos a la voluntad de quien actuó; es en el negocio jurídico donde los efectos son exactamente los que quiso su autor.',
  elementos=[
   ('En Chile no existe: acto y negocio jurídico son sinónimos',
    ['sinonimos', 'no existe en chile', 'indistintamente', 'lo mismo', 'sin mayor rigor'],
    '¿Cómo se usan en Chile las dos expresiones?'),
   ('En el acto en sentido estricto los efectos no siempre coinciden con lo querido, y pueden ser ajenos a la voluntad',
    ['no siempre', 'ajenos a la voluntad', 'no los quiso', 'distintos de lo querido', 'no coinciden'],
    '¿Qué caracteriza, para esa doctrina, los efectos de la segunda categoría?'),
   ('Lo que el alumno atribuye al acto en sentido estricto (efectos exactamente queridos) es propio del negocio jurídico',
    ['propio del negocio', 'corresponde al negocio', 'confunde las categorias', 'eso describe el negocio', 'exactamente los que quiso'],
    '¿A cuál de las dos categorías corresponde lo que el alumno dice del acto en sentido estricto?')],
  articulos='',
  objetivo='Evaluar si el alumno detecta el origen comparado de la distinción entre negocio y acto jurídico, que en Chile no existe, y cómo se caracteriza el acto en sentido estricto.',
  respaldo=['I.3']),

 dict(sub='T04.1',
  caso='Un alumno escribe: "El art. 1445 distingue expresamente entre requisitos de existencia y requisitos de validez. Entre los requisitos de existencia están la voluntad, el objeto lícito y la causa lícita; por eso, si un contrato tiene causa ilícita, es inexistente y no produce efecto alguno."',
  enunciado=ENUN,
  respuesta='Hay dos errores.\n\nPrimero, el art. 1445 no distingue expresamente entre existencia y validez: enumera lo que se necesita para que una persona se obligue por un acto o declaración de voluntad, sin hablar nunca de existencia. La distinción es una construcción de parte de la doctrina, y el silencio del Código es, precisamente, el argumento central de quienes la rechazan y sostienen que solo hay requisitos de eficacia.\n\nSegundo, aun dentro de la doctrina que acepta la distinción, el alumno confunde la causa con la causa lícita (y el objeto con el objeto lícito). La voluntad, el objeto y la causa son requisitos de existencia; en cambio, el objeto lícito y la causa lícita son requisitos de validez, del otro grupo: los que el acto necesita para mantenerse sano. No es lo mismo tener causa que tener una causa lícita. Un contrato con causa ilícita nace, pero viciado, y queda expuesto a que se declare su nulidad: no es inexistente.',
  elementos=[
   ('El art. 1445 no habla de existencia: la distinción es de la doctrina',
    ['doctrinal', 'construccion de la doctrina', 'no habla de existencia', 'nunca habla', 'la doctrina la creo'],
    '¿Usa el art. 1445, en algún momento, la palabra existencia?'),
   ('El objeto y la causa son requisitos de existencia, pero su licitud es un requisito de validez',
    ['confunde', 'no es lo mismo', 'otro grupo', 'mantenerse sano', 'para mantenerse'],
    '¿Es lo mismo que el acto tenga causa que el que esa causa sea lícita?'),
   ('Un acto con causa ilícita nace viciado y se sanciona con nulidad, no con inexistencia',
    ['nulidad', 'nulo', 'nace viciado', 'si nace', 'nace pero'],
    'Si el acto con causa ilícita alcanza a nacer, ¿qué sanción puede caerle después?')],
  articulos='1445',
  objetivo='Evaluar si el alumno sabe que la distinción entre existencia y validez es doctrinal y no del texto del Código, y si separa los requisitos de existencia (voluntad, objeto, causa) de los de validez (su licitud, la voluntad sin vicios, la capacidad).',
  respaldo=['I.7.1', 'I.7.2']),
]

INFORME = dict(titulo='Detección de error · Tanda 7: preguntas del borrador reescritas', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
