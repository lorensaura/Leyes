# Evaluación de Acto Jurídico, tanda 8: la pregunta de Detección de error del borrador del
# 2026-10-07 que cae en esta tanda (aj-det-002, convención y contrato, y las dos clasificaciones de
# unilateral y bilateral), reescrita con los criterios actuales: palabras clave sin tildes, 4 a 6
# por elemento, que no estén en el párrafo ni en su repregunta. El caso, el enunciado y la
# respuesta no cambian. El art. 1386 está en I.5 (autonomía de la voluntad), que se agrega como
# respaldo. Se carga con subir_eval.py lote_det8p --actualizar (conserva su id).
TABLA = 'Detección de error'
PREFIJO = 'aj-det'

ITEMS = [
 dict(sub='T05.01',
  caso='Un alumno escribe en su prueba: "Todo acto jurídico bilateral es un contrato. Por eso, cuando el comprador paga el precio y el vendedor hace la tradición de la cosa vendida, se celebran dos contratos nuevos. Además, como la donación solo obliga al donante, la donación es un acto jurídico unilateral, igual que el testamento."',
  enunciado='Identifique y corrija los errores de este razonamiento.',
  respuesta='Hay dos errores.\n\nPrimero, no todo acto jurídico bilateral es un contrato. Todo acto bilateral es una convención, y solo es contrato la convención dirigida a crear obligaciones. El pago del precio y la tradición de la cosa no crean obligaciones, sino que extinguen las que nacieron de la compraventa: son convenciones, pero no contratos.\n\nSegundo, el alumno confunde dos clasificaciones distintas. La donación es un acto jurídico bilateral, porque es un contrato y necesita que el donatario la acepte (art. 1386): no basta la voluntad del donante para que nazca. Que solo el donante quede obligado la hace un contrato unilateral en el sentido del art. 1439, que mira cuántas partes de un contrato ya formado quedan obligadas, no cuántas partes se necesitan para que el acto exista. El testamento, en cambio, sí es un acto jurídico unilateral, porque nace con la sola voluntad del testador.',
  elementos=[
   ('Todo acto bilateral es convención; solo es contrato la convención que crea obligaciones',
    ['convencion', 'crea obligaciones', 'genera obligaciones', 'dirigida a crear', 'hacer nacer obligaciones'],
    '¿Qué debe buscar un acuerdo de voluntades para ser contrato?'),
   ('El pago y la tradición extinguen obligaciones: son convenciones, no contratos',
    ['extinguen', 'ponen fin', 'no son contratos', 'terminan la obligacion', 'cumplimiento'],
    '¿Qué efecto tiene el pago del precio sobre lo que debía el comprador?'),
   ('La donación es un acto bilateral: requiere la aceptación del donatario (art. 1386)',
    ['1386', 'aceptacion del donatario', 'que la acepte', 'dos voluntades', 'requiere aceptacion'],
    'Para que exista una donación, ¿basta con que el donante quiera donar?'),
   ('Que obligue solo al donante la hace un contrato unilateral (art. 1439): se confunden número de partes y número de obligados',
    ['1439', 'contrato unilateral', 'numero de obligados', 'partes obligadas', 'quedan obligadas', 'dos clasificaciones'],
    '¿La palabra unilateral significa lo mismo cuando se habla del acto jurídico que cuando se habla del contrato?')],
  articulos='1386, 1439',
  objetivo='Evaluar si el alumno detecta la confusión entre convención y contrato, y entre la clasificación de actos unilaterales/bilaterales (número de partes para formarse) y la de contratos unilaterales/bilaterales (número de partes obligadas).',
  respaldo=['I.8.1', 'I.5']),
]

INFORME = dict(titulo='Detección de error · Tanda 8: pregunta del borrador reescrita', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
