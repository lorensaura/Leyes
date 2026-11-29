# Evaluación de Acto Jurídico, tanda 8: la pregunta de Aplicación del borrador del 2026-10-07 que cae
# en los temas de esta tanda (aj-aplic-002, administración y disposición), reescrita con los
# criterios actuales: palabras clave sin tildes, 4 a 6 por elemento, que no estén en el caso, el
# enunciado ni su repregunta ("administracion" y "disposicion" están en el enunciado), y repreguntas
# que no regalan la respuesta. El caso explica ahora qué es una curadora (figura de Personas). La
# respuesta modelo no cambia. Se carga con subir_eval.py lote_aplic8p --actualizar (conserva su
# id); como el caso cambió, primero se parcha ese texto en Airtable por su id.
TABLA = 'Aplicación'
PREFIJO = 'aj-aplic'

ITEMS = [
 dict(sub='T05.04',
  caso='Mariana es curadora de los bienes de su hermano Clemente (la persona que administra los bienes de quien no puede hacerlo por sí mismo). Durante el año realiza tres gestiones: (1) contrata a un gasfíter para reparar las cañerías de la casa de Clemente y paga la cuenta con dinero de él; (2) cobra todos los meses las rentas del departamento que Clemente tiene arrendado; y (3) firma, por sí sola y sin pedir autorización a nadie, una escritura por la cual constituye hipoteca sobre la casa de Clemente para garantizar un préstamo destinado a remodelar el departamento.',
  enunciado='Clasifique cada una de las tres gestiones según la distinción entre actos de administración y actos de disposición, e indique qué exigencia adicional, si alguna, debía cumplir Mariana en cada caso.',
  respuesta='La reparación de las cañerías y el cobro de las rentas son actos de administración: conservan el patrimonio de Clemente, no lo disminuyen. El curador puede y debe administrar los bienes de su pupilo (art. 391), de modo que Mariana podía realizarlos sin cumplir ninguna exigencia especial.\n\nLa hipoteca, en cambio, es un acto de disposición: grava la casa y, con ello, compromete el patrimonio de Clemente. Para gravar con hipoteca los bienes del pupilo, el tutor o curador necesita autorización judicial previa (art. 393), que Mariana no obtuvo.\n\nLa distinción importa precisamente para quienes actúan por cuenta de otro: es común que la ley les permita administrar libremente, pero les exija requisitos adicionales para disponer.',
  elementos=[
   ('La reparación y el cobro de rentas son actos de administración, porque conservan el patrimonio',
    ['conservan', 'conservar el patrimonio', 'mantienen el patrimonio', 'no lo disminuyen', 'gestion ordinaria'],
    '¿Qué efecto tienen esas dos gestiones sobre los bienes de Clemente?'),
   ('El curador puede y debe administrar los bienes del pupilo sin autorización especial (art. 391)',
    ['391', 'puede y debe', 'debe administrar', 'ninguna exigencia', 'sin requisito especial'],
    '¿Qué facultad le reconoce la ley a quien tiene a su cargo los bienes de un pupilo respecto de su gestión ordinaria?'),
   ('La hipoteca es un acto de disposición, porque grava el bien y compromete el patrimonio',
    ['grava', 'compromete el patrimonio', 'disminuye', 'merma', 'lo reduce'],
    '¿Qué le ocurre al patrimonio de Clemente cuando su casa queda afecta a una garantía?'),
   ('Para gravar con hipoteca los bienes del pupilo se requiere autorización judicial previa (art. 393)',
    ['autorizacion judicial', '393', 'permiso del juez', 'autorizacion del juez', 'juez debe autorizar'],
    '¿Qué control externo exige la ley antes de que el curador comprometa de esa forma los bienes de su pupilo?')],
  articulos='391, 393',
  objetivo='Evaluar si el alumno distingue actos de administración y de disposición por su efecto sobre el patrimonio, y si conecta la distinción con su utilidad práctica: las exigencias adicionales para quien actúa por cuenta de otro.',
  respaldo=['I.8.4']),
]

INFORME = dict(titulo='Aplicación · Tanda 8: pregunta del borrador reescrita', puntos=[], cobertura=[], revisar=[], avisos=[], redundancia='')
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]
