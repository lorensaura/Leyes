# Prueba propia de la tanda 9, Detección de error (ver prueba_respuestas.py).
D = 'lote_det9'
PRUEBAS = [
 (D, 3, 'bien', 'Callar no es una forma tácita de aceptar: el silencio solo, sin hechos, nunca es manifestación de voluntad. En el caso del abogado es la ley la que le da ese valor. Y el juez puede valorar un silencio circunstanciado aunque ninguna ley lo diga.'),
 (D, 3, 'mal', 'El razonamiento es correcto: el silencio es aceptación tácita y el juez solo puede darle valor cuando la ley lo autoriza, como en el art. 2125.'),
 (D, 7, 'bien', 'No puede retractarse si se comprometió a esperar, esa retractación no vale. Y aunque se retracte a tiempo, debe pagar los gastos y perjuicios del destinatario, salvo que prefiera cumplir el contrato.'),
 (D, 7, 'mal', 'Está bien: la retractación tempestiva libera al oferente de toda responsabilidad, porque no hubo contrato, y puede retractarse aunque prometió esperar.'),
 (D, 9, 'bien', 'La oferta de palabra hay que aceptarla en el momento. La escrita, en 24 horas si viven en la misma ciudad o a vuelta de correo si viven en otra. La videollamada es como una oferta verbal: hay que contestar en el mismo acto.'),
 (D, 9, 'mal', 'La oferta verbal se acepta en 24 horas y la escrita siempre a vuelta de correo; la videollamada es escrita.'),
 (D, 16, 'bien', 'La de goce sirve para tener derechos y la de ejercicio para ejercerlos uno mismo. El niño sí es dueño, solo que no puede venderlo él. Y nadie carece totalmente de capacidad de goce, porque sería negarle su calidad de persona.'),
 (D, 16, 'mal', 'Tiene razón, el niño no es dueño hasta los 18 y los dementes carecen de capacidad de goce, por eso no son sujetos de derecho.'),
 (D, 20, 'bien', 'La mujer casada ya no es incapaz desde la reforma de 1989. El disipador necesita un decreto judicial de interdicción para ser incapaz. Y los relativamente incapaces pueden actuar autorizados además de representados.'),
 (D, 20, 'mal', 'Es correcto que la mujer casada es relativamente incapaz y que el disipador lo es desde que dilapida; además siempre actúan representados.'),
 (D, 30, 'bien', 'Protegen a los terceros. Si falta la notificación de la cesión, la cesión es inoponible pero no nula. Si faltan los avisos, quien debía publicarlos indemniza los perjuicios.'),
 (D, 30, 'mal', 'Es correcto: la cesión no notificada es nula y los avisos omitidos hacen inoponible el acto; ambas protegen a las partes.'),
]
