# Evaluación de Acto Jurídico, tanda 7: las dos preguntas de Justificación del borrador del
# 2026-10-07 que caen en los temas de esta tanda (aj-just-001, hechos jurídicos, y aj-just-002, la
# pregunta de cédula sobre la inexistencia), reescritas con los criterios actuales. Se cargan con
# subir_eval.py lote_just7p --actualizar (conservan su id; el enunciado no cambia).
TABLA = 'Justificación'
PREFIJO = 'aj-just'

ITEMS = [
 dict(sub='T01.2',
  caso='',
  enunciado='¿Por qué se afirma que los actos jurídicos son, específicamente, hechos jurídicos humanos lícitos, y no cualquier hecho jurídico humano?',
  respuesta='Porque los hechos jurídicos humanos, los que resultan de una conducta del hombre a la que el ordenamiento atribuye consecuencias jurídicas, se dividen en dos clases: los lícitos, que el ordenamiento admite y protege, y los ilícitos, que prohíbe o que lesionan injustamente el interés de otro, como los delitos y cuasidelitos.\n\nEl acto jurídico pertenece solo a la primera clase. Un delito o un cuasidelito también produce consecuencias jurídicas, como la obligación de indemnizar el daño causado, pero no son los efectos que su autor buscaba y que el derecho reconoce y garantiza: son una consecuencia que la ley le impone. Por eso el acto jurídico no es más que un hecho jurídico humano y lícito.',
  elementos=[
   ('Los hechos humanos se dividen en lícitos (admitidos y protegidos) e ilícitos (prohibidos o que lesionan a otro)',
    ['se dividen', 'admite y protege', 'prohibe', 'lesionan', 'dos clases'],
    '¿Cómo se clasifican los hechos que provienen de una conducta humana?'),
   ('Los delitos y cuasidelitos son hechos ilícitos',
    ['delitos', 'cuasidelitos', 'delito', 'cuasidelito', 'responsabilidad extracontractual'],
    '¿Qué ejemplos de la segunda categoría da la doctrina?'),
   ('El hecho ilícito produce efectos (indemnizar), pero no los que su autor buscaba y el derecho reconoce',
    ['indemnizar', 'no los buscaba', 'consecuencia impuesta', 'no los quiso', 'le impone la ley'],
    '¿Produce efectos un hecho ilícito? ¿Son los que su autor quería?')],
  articulos='',
  objetivo='Evaluar si el alumno entiende que la licitud es lo que distingue al acto jurídico dentro del género más amplio de los hechos jurídicos humanos.',
  respaldo=['I.3', 'I.4']),

 dict(sub='T04.2',
  caso='',
  enunciado='¿Puede un acto jurídico ser inexistente en el derecho chileno? Explique las dos posiciones doctrinales sobre los requisitos del acto jurídico y la sanción que cada una asigna cuando falta alguno.',
  respuesta='No se responde con un sí o un no, sino exponiendo las dos tesis.\n\nPara la doctrina que distingue entre requisitos de existencia y de validez, todo depende de cuál requisito falte. Si falta la voluntad, el objeto, la causa o las solemnidades exigidas para la existencia, el acto no nace a la vida del derecho y no produce efecto alguno: es la nada misma. Si falta un requisito de validez (voluntad libre de vicios, objeto lícito, causa lícita, capacidad o las solemnidades exigidas para la validez), el acto nace, pero viciado, expuesto a que se declare su nulidad.\n\nPara la doctrina que rechaza esa distinción, el Código nunca habla de existencia: el art. 1444 describe ineficacia (el acto no produce efecto alguno o degenera en otro diferente) y el art. 1445 enumera los requisitos para obligarse sin distinguir entre existencia y validez. Por eso todos los requisitos son condiciones de eficacia, y su ausencia se sanciona siempre con nulidad, absoluta o relativa según el caso.',
  elementos=[
   ('Para la doctrina que distingue, sin voluntad, objeto, causa o solemnidades de existencia el acto no nace',
    ['no nace', 'la nada', 'voluntad objeto y causa', 'requisitos de existencia', 'no produce efecto alguno'],
    'Según quienes separan dos clases de requisitos, ¿qué le pasa al acto al que le falta, por ejemplo, el objeto?'),
   ('Sin un requisito de validez (voluntad sin vicios, licitud, capacidad) el acto nace viciado y puede anularse',
    ['nace viciado', 'requisitos de validez', 'nace pero', 'puede anularse', 'expuesto'],
    '¿Y si lo que falta es la capacidad o la licitud del objeto: el acto alcanza a nacer?'),
   ('La doctrina contraria: el Código no habla de existencia; los arts. 1444 y 1445 tratan requisitos de eficacia',
    ['eficacia', '1444', '1445', 'nunca habla de existencia', 'ineficacia'],
    '¿Qué palabra usan, o dejan de usar, los artículos del Código que enumeran lo que el acto necesita?'),
   ('Para esa doctrina, la falta de cualquier requisito se sanciona siempre con nulidad, absoluta o relativa',
    ['siempre nulidad', 'absoluta o relativa', 'solo nulidad', 'siempre con nulidad', 'sancion es la nulidad'],
    'Si el Código no reconoce otra sanción, ¿con cuál queda todo acto al que le falta un requisito?')],
  articulos='1444, 1445',
  objetivo='Evaluar si el alumno responde la pregunta clásica de cédula exponiendo las dos tesis sobre los requisitos del acto jurídico, con la sanción que cada una asigna.',
  respaldo=['I.7', 'I.7.1', 'I.7.2']),
]

INFORME = dict(titulo='Justificación · Tanda 7: preguntas del borrador reescritas', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
