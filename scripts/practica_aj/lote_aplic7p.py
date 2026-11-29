# Evaluación de Acto Jurídico, tanda 7: las dos preguntas de Aplicación del borrador del 2026-10-07
# que caen en los temas de esta tanda (aj-aplic-001, elementos esenciales, y aj-aplic-003, elementos
# de la naturaleza), reescritas con los criterios actuales: palabras clave sin tildes, 4 a 6 por
# elemento, que no estén en el caso ni en el enunciado, y repreguntas que no regalan la respuesta.
# Se cargan con subir_eval.py lote_aplic7p --actualizar (conservan su id). El caso de aj-aplic-001
# cambió (comillas simples por dobles), así que primero se parchó ese texto en Airtable por su id.
TABLA = 'Aplicación'
PREFIJO = 'aj-aplic'

ITEMS = [
 dict(sub='T03.1',
  caso='Rodrigo le entrega su bicicleta de montaña a su vecino Ignacio, y este, a cambio, le entrega su guitarra eléctrica. Ambos firman un documento donde llaman al acuerdo "contrato de compraventa de bicicleta", dejando constancia de que "el precio se paga en especie, mediante la entrega de la guitarra eléctrica".',
  enunciado='¿Es correcta la calificación jurídica que Rodrigo e Ignacio le dieron a su acuerdo? Fundamente.',
  respuesta='No es correcta. Los elementos esenciales son aquellos sin los cuales el acto no produce efecto alguno o degenera en otro diferente (art. 1444). Los específicos son propios de cada acto: sin ellos, el acto puede seguir existiendo, pero como uno distinto del que las partes quisieron celebrar.\n\nEl precio en dinero es un elemento esencial específico, propio de la compraventa. Como Rodrigo e Ignacio acordaron que la contraprestación por la bicicleta fuera la guitarra eléctrica, y no una suma de dinero, el acto degenera en otro: lo que realmente celebraron es una permuta, cualquiera sea el nombre que le hayan dado en el documento.',
  elementos=[
   ('El precio en dinero es un elemento esencial específico de la compraventa',
    ['precio en dinero', 'esencial', 'propio de la compraventa', 'pagarse en dinero', 'sin dinero no hay'],
    '¿Qué rasgo del precio es indispensable para que haya compraventa?'),
   ('Si falta un elemento esencial específico, el acto degenera en otro distinto (art. 1444)',
    ['degenera', '1444', 'otro diferente', 'acto distinto', 'otro contrato'],
    '¿Qué ocurre con un acto al que le falta un elemento propio de su tipo?'),
   ('Celebraron una permuta, cualquiera sea el nombre que le dieron',
    ['permuta', 'cambio de cosas', 'una cosa por otra', 'aunque lo llamen', 'cualquiera sea el nombre'],
    '¿Qué acto celebraron realmente, y qué importancia tiene cómo lo llamaron?')],
  articulos='1444',
  objetivo='Evaluar si el alumno identifica un elemento esencial específico y sabe que su falta hace degenerar el acto en otro, sin importar el nombre que le den las partes.',
  respaldo=['I.6.1']),

 dict(sub='T03.2',
  caso='Francisca vende a Jorge su automóvil usado. En el contrato, escrito y firmado por ambos, se pacta lo siguiente: el precio es de $6.000.000; se pagará en dos cuotas, la segunda a los 60 días; y Francisca "no responde de los defectos ocultos que pudiera tener el vehículo". Nada se dice sobre la evicción. Dos meses después, un tercero reclama ser el verdadero dueño del auto, y Jorge descubre además una falla oculta en el motor que Francisca desconocía.',
  enunciado='Clasifique, según la estructura del acto jurídico, el precio, el plazo para pagar la segunda cuota, la obligación de sanear la evicción y la obligación de sanear los vicios redhibitorios. Con esa clasificación, ¿responde Francisca de la evicción y de la falla del motor?',
  respuesta='El precio es un elemento esencial de la compraventa: sin él, el acto no produce efecto alguno o degenera en otro diferente (art. 1444).\n\nEl plazo de 60 días para pagar la segunda cuota es un elemento accidental: ni la ley lo sobreentiende ni es necesario para que el acto produzca efectos; existe solo porque las partes lo agregaron mediante una cláusula expresa, y afecta la eficacia del acto.\n\nLa obligación de sanear la evicción y la de sanear los vicios redhibitorios son elementos de la naturaleza: la ley las incorpora automáticamente cuando las partes guardan silencio, sin necesidad de una cláusula especial; pero como no son esenciales, las partes pueden modificarlas o eliminarlas si lo pactan (art. 1444).\n\nPor eso Francisca responde de la evicción, sobre la cual el contrato guardó silencio, pero no de la falla del motor, porque las partes excluyeron expresamente el saneamiento de los defectos ocultos.',
  elementos=[
   ('El precio es un elemento esencial de la compraventa',
    ['esencial', 'de la esencia', 'esenciales', 'sin precio no hay', 'no produce efecto alguno'],
    '¿Podría haber compraventa si las partes no hubieran fijado precio alguno?'),
   ('El plazo para pagar es un elemento accidental: existe solo por cláusula expresa de las partes',
    ['accidental', 'accidentales', 'clausula expresa', 'solo si se pacta', 'lo agregaron las partes'],
    'Si el contrato no hubiera dicho nada sobre cuotas, ¿la ley habría agregado por sí sola un plazo para pagar?'),
   ('El saneamiento de la evicción y de los vicios redhibitorios es un elemento de la naturaleza: la ley lo incorpora si las partes guardan silencio',
    ['naturaleza', 'elemento natural', 'guardan silencio', 'sin necesidad de clausula', 'la ley las incorpora'],
    '¿Qué ocurre con la obligación de sanear cuando el contrato no dice nada sobre ella?'),
   ('Como no es esencial, el saneamiento puede excluirse por pacto: responde de la evicción, no de la falla del motor',
    ['excluir', 'excluyeron', 'eliminar', 'pueden modificarlas', 'por pacto'],
    'Si la obligación de sanear no es esencial, ¿qué pueden hacer las partes con ella al contratar?')],
  articulos='1444',
  objetivo='Evaluar si el alumno clasifica correctamente elementos esenciales, de la naturaleza y accidentales en un contrato concreto, y si extrae la consecuencia práctica: lo natural rige en silencio de las partes, pero puede excluirse por pacto.',
  respaldo=['I.6']),
]

INFORME = dict(titulo='Aplicación · Tanda 7: preguntas del borrador reescritas', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
