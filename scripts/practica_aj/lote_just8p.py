# Evaluación de Acto Jurídico, tanda 8: la pregunta de Justificación del borrador del 2026-10-07 que
# cae en esta tanda (aj-just-003, por qué el testamento sigue siendo unilateral), reescrita con los
# criterios actuales: palabras clave sin tildes, 4 a 6 por elemento, sin palabras sueltas muy
# generales ("efectos"). El enunciado y la respuesta no cambian. Se carga con subir_eval.py
# lote_just8p --actualizar (conserva su id).
TABLA = 'Justificación'
PREFIJO = 'aj-just'

ITEMS = [
 dict(sub='T05.01',
  caso='',
  enunciado='¿Por qué el testamento sigue siendo un acto jurídico unilateral, aunque el heredero deba aceptar después la herencia?',
  respuesta='Porque la clasificación entre actos unilaterales, bilaterales y plurilaterales mira cuántas partes deben manifestar su voluntad para que el acto se forme, es decir, para que nazca a la vida jurídica.\n\nEl testamento nace con la sola voluntad del testador: es un acto unilateral, y además simple, porque proviene de una sola persona.\n\nLa aceptación del heredero no es una voluntad que concurra a formar el testamento, sino una condición para que ese acto, ya nacido, despliegue todos sus efectos. Calificarlo de bilateral por esa aceptación confunde el momento de formación del acto con el de producción de sus efectos.',
  elementos=[
   ('La clasificación mira cuántas partes deben manifestar su voluntad para que el acto se forme o nazca',
    ['se forme', 'formacion', 'nazca', 'cuantas partes', 'numero de partes'],
    '¿En qué momento de la vida del acto se fija si es unilateral o bilateral?'),
   ('El testamento nace con la sola voluntad del testador',
    ['sola voluntad', 'voluntad del testador', 'solo el testador', 'basta el testador', 'unica voluntad'],
    '¿Quién tiene que querer el testamento para que este exista?'),
   ('La aceptación del heredero es una condición para que el acto ya nacido produzca todos sus efectos, no un requisito de su formación',
    ['condicion', 'ya nacido', 'despliegue', 'produzca efectos', 'no es requisito'],
    '¿Qué función cumple la aceptación respecto de un testamento que ya existe?')],
  articulos='',
  objetivo='Evaluar si el alumno fundamenta la clasificación unilateral/bilateral en el número de partes necesarias para la formación del acto, distinguiendo formación y efectos.',
  respaldo=['I.8.1']),
]

INFORME = dict(titulo='Justificación · Tanda 8: pregunta del borrador reescrita', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
