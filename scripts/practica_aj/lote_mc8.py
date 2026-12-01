# Evaluación de Acto Jurídico, tanda 7: Capítulo I sin las clasificaciones (temas 1 a 4) y
# Modalidades (tema 29). Discriminación MC.
# Mismos criterios y cantidades que lote_aplic7.py (en este tipo no hay preguntas del borrador del
# 2026-10-07 en estos temas: las tres de ese borrador son de clasificaciones, tanda 8). Total: 30.
# Criterios de lote_mc7.py: el caso da hechos y no calificaciones; distractores que son errores
# jurídicos reales; en cada pregunta una opción llega a la conclusión correcta por una razón
# equivocada (la "semi correcta"), y su letra también rota; todas las opciones con el mismo formato
# "Conclusión: razón"; paridad de extensión; palabras absolutas repartidas entre correctas e
# incorrectas.
# Preguntas en negativo (Laura las aprobó el 2026-11-29 y pidió unas pocas por tanda): tres, en
# hechos jurídicos (¿cuál NO es un hecho jurídico?), requisitos de existencia (¿en cuál NO falta un
# requisito de existencia?) y modalidades (¿cuál NO admite una modalidad?). Regla de Laura: todos
# los hechos del caso parecen actos corrientes y razonables, y lo que los distingue tiene que
# saberlo la alumna, no leerse en la redacción.
# La posición de la correcta se reparte al final con POSICION: las opciones se redactan con la
# correcta primero y después [semi correcta, incorrecta, incorrecta].
#
# Formato de cada ítem: el mismo de lote_mc1.py.
TABLA = 'Discriminación MC'
PREFIJO = 'aj-mc'

SEMI = 'Incorrecto. Llega a la conclusión correcta por una razón equivocada: '

ITEMS = [
 # T01.1 La teoría del acto jurídico en el Código Civil (0 exámenes: 1)
 dict(sub='T01.1',
  caso='En una prueba se le pregunta a una alumna en qué parte del Código Civil chileno está regulada la teoría general del acto jurídico.',
  enunciado='¿Qué debe responder?',
  opciones=[
   ('En ninguna: es una construcción doctrinal sobre los arts. 1445 a 1469 y 1681 a 1697.',
    'CORRECTO. El Código chileno no tiene un título ni un capítulo dedicado a la teoría general. La doctrina la construyó sobre el título De los actos y declaraciones de voluntad (arts. 1445 a 1469) y el de la nulidad y la rescisión (arts. 1681 a 1697), que rigen a todo acto salvo limitación de su texto o de la naturaleza de las cosas.'),
   ('En ninguna: el Código no tiene normas que se apliquen a los actos que no son contratos.',
    SEMI + 'las normas de los arts. 1445 a 1469 y 1681 a 1697 rigen a todo acto jurídico, no solo a los contratos, salvo que su texto o la naturaleza de las cosas las limite.'),
   ('En un título propio del libro I, siguiendo el modelo del Código alemán de su época.',
    'Incorrecto. El Código chileno sigue a la mayoría de los códigos, que no regulan una teoría general; el alemán es una de las pocas excepciones.'),
   ('En el título De los contratos, que solo rige para los contratos bilaterales.',
    'Incorrecto. No hay una parte general en el Código, y las normas en que se apoya la teoría rigen a todo acto jurídico.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la teoría del acto jurídico es una construcción doctrinal sobre normas del Código que rigen a todo acto.',
  respaldo=['I.2']),

 # T01.2 Hechos jurídicos (0 exámenes: 1). En negativo.
 dict(sub='T01.2',
  caso='Cuatro cosas que hace Joaquín un mismo día en Talca: compra pan en el almacén de la esquina; firma su testamento ante notario; choca por descuido el auto estacionado de un vecino; y acepta la herencia de su abuelo, que murió el mes pasado.',
  enunciado='¿Cuál de estas conductas NO es un acto jurídico?',
  opciones=[
   ('El choque: es un hecho humano ilícito, aunque obligue a indemnizar.',
    'CORRECTO. El acto jurídico es un hecho jurídico humano y lícito. El choque causado por descuido también tiene consecuencias jurídicas (la obligación de indemnizar), pero es un hecho ilícito, un cuasidelito. La compra, el testamento y la aceptación de la herencia son actos jurídicos.'),
   ('El choque: no hubo ningún contrato entre Joaquín y su vecino.',
    SEMI + 'no solo los contratos son actos jurídicos: el testamento y la aceptación de la herencia también lo son. El choque no lo es porque es un hecho ilícito.'),
   ('El testamento: es unilateral, y solo los contratos son actos jurídicos.',
    'Incorrecto. El testamento es un acto jurídico unilateral: un hecho humano y lícito que produce los efectos queridos por su autor.'),
   ('La aceptación: la herencia la produce la muerte, un hecho natural.',
    'Incorrecto. La muerte del abuelo es un hecho natural, pero aceptar la herencia es una manifestación de voluntad de Joaquín: un acto jurídico.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que el acto jurídico es un hecho humano lícito y lo distingue del hecho ilícito (pregunta en negativo).',
  respaldo=['I.3']),

 # T01.3 Acto jurídico y negocio jurídico (0 exámenes: 1)
 dict(sub='T01.3',
  caso='Una alumna lee un libro italiano que distingue el negocio jurídico del acto jurídico en sentido estricto, y pregunta en clases si en Chile un testamento es lo uno o lo otro.',
  enunciado='¿Qué corresponde responderle?',
  opciones=[
   ('Que en Chile da igual: las dos expresiones se usan como sinónimos.',
    'CORRECTO. En Chile esa distinción no existe: acto jurídico y negocio jurídico se usan, sin mayor rigor, como sinónimos.'),
   ('Que en Chile da igual: el testamento no es ni acto ni negocio jurídico.',
    SEMI + 'el testamento sí es un acto jurídico. Da igual cómo se lo llame porque en Chile ambas expresiones son sinónimos.'),
   ('Que es acto en sentido estricto, porque produce efectos tras la muerte.',
    'Incorrecto. Esa distinción no existe en Chile, y en ella no importa cuándo se producen los efectos, sino si coinciden con lo querido por el autor.'),
   ('Que es negocio jurídico, y por eso no le rigen las reglas de los actos.',
    'Incorrecto. En Chile acto jurídico y negocio jurídico son sinónimos, y las reglas de los actos jurídicos rigen igual al testamento.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que en Chile acto jurídico y negocio jurídico son sinónimos.',
  respaldo=['I.3']),

 # T01.4 Concepto de acto jurídico y sus elementos (2 exámenes: 2)
 dict(sub='T01.4',
  caso='En un asado, Andrés le dice en broma a su amigo Benjamín, frente a todos: "Te vendo mi auto por mil pesos". Benjamín, riéndose, responde: "Acepto".',
  enunciado='¿Hay compraventa del auto?',
  opciones=[
   ('No: la manifestación no responde a una intención real y seria de vender.',
    'CORRECTO. El acto jurídico es una manifestación de voluntad, y no produce efectos la que no responde a una intención real y seria, aunque tenga toda la apariencia de serlo.'),
   ('No: la compraventa de un auto exige siempre escritura pública.',
    SEMI + 'la compraventa de un auto no exige ninguna solemnidad. Lo que falta aquí es una intención real y seria de vender.'),
   ('Sí: hubo palabras exteriorizadas, y eso basta para formar el acto.',
    'Incorrecto. La voluntad debe exteriorizarse, pero también responder a una intención real y seria; una broma no la tiene.'),
   ('Sí: para el derecho solo cuenta lo que se declaró en voz alta.',
    'Incorrecto. Una manifestación sin intención real y seria no produce efectos, por mucho que se haya dicho en voz alta.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la manifestación de voluntad debe responder a una intención real y seria.',
  respaldo=['I.4']),

 dict(sub='T01.4',
  caso='Mónica arrienda un departamento en Concepción y queda obligada a pagar la renta cada mes.',
  enunciado='¿De dónde provienen los efectos obligatorios de ese contrato?',
  opciones=[
   ('De la voluntad, en forma inmediata, y de la ley, en forma mediata.',
    'CORRECTO. Los efectos del acto tienen dos causas que operan en planos distintos: de forma inmediata, la voluntad de quien actúa; de forma mediata, la ley, que reconoce a los particulares el poder de crear relaciones de derecho.'),
   ('De la voluntad y de la ley: la ley fija siempre el contenido del contrato.',
    SEMI + 'son las partes las que deciden el contenido de lo que celebran, dentro de la ley. La ley es causa mediata porque reconoce el poder de la voluntad, no porque fije el contenido.'),
   ('Solo de la voluntad: la ley no interviene en lo que las partes pactan.',
    'Incorrecto. Sin el respaldo de la ley, la sola voluntad no bastaría para producir ningún efecto: los efectos se producen porque el derecho sanciona la manifestación de voluntad.'),
   ('Solo de la ley: la voluntad de las partes no produce efecto alguno.',
    'Incorrecto. La voluntad es la causa inmediata de los efectos; la ley, la mediata.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que los efectos del acto jurídico tienen dos causas: la voluntad y la ley.',
  respaldo=['I.4']),

 # T02.1 Concepto y fundamento de la autonomía de la voluntad (2 exámenes: 2)
 dict(sub='T02.1',
  caso='Dos empresas de Calama firman un contrato de suministro por tres años. Al primer año, una de ellas quiere salirse porque encontró un proveedor más barato.',
  enunciado='¿Puede salirse por su sola voluntad?',
  opciones=[
   ('No: cualquier contrato legalmente celebrado es ley para las partes.',
    'CORRECTO. La autonomía de la voluntad permite vincularse o no; pero quien se vinculó queda obligado, porque el contrato tiene una fuerza obligatoria equivalente a la de la ley (art. 1545).'),
   ('No: los contratos de suministro duran lo que fija la ley.',
    SEMI + 'el plazo lo fijaron las partes, no la ley. Lo que impide salirse es que el contrato las obliga como una ley (art. 1545).'),
   ('Sí: la autonomía de la voluntad le permite salir cuando quiera.',
    'Incorrecto. La autonomía permite decidir si vincularse, pero una vez vinculada la parte queda obligada (art. 1545).'),
   ('Sí: los contratos de larga duración pueden terminarse dando aviso.',
    'Incorrecto. Esa facultad existe solo si la ley o el propio contrato la dan. Por regla general, el contrato obliga como una ley para los contratantes, aunque deje de convenirle a una de ellas.')],
  correcta='A',
  articulos='1545',
  objetivo='Evaluar si el alumno funda la fuerza obligatoria del contrato en la autonomía de la voluntad y el art. 1545.',
  respaldo=['I.5.1']),

 dict(sub='T02.1',
  caso='En clases, la profesora pregunta cuál es el fundamento último de la teoría general del acto jurídico.',
  enunciado='¿Cuál es la respuesta correcta?',
  opciones=[
   ('La autonomía de la voluntad, que une las ideas de libertad y de voluntad.',
    'CORRECTO. El fundamento último de la teoría es el principio de la autonomía de la voluntad, nacido de la unión de dos ideas, libertad y voluntad, en el pensamiento del siglo XVIII.'),
   ('La autonomía de la voluntad, que el Código define en el art. 1545.',
    SEMI + 'el art. 1545 no define la autonomía de la voluntad: es la norma más importante que la reconoce, al dar al contrato fuerza de ley.'),
   ('El orden público, que permite a la ley imponer contratos.',
    'Incorrecto. El orden público es un límite de la autonomía de la voluntad, no su fundamento.'),
   ('La buena fe, que obliga a cumplir lo pactado y todo lo que emana de ello.',
    'Incorrecto. La buena fe rige la ejecución de los contratos, pero el fundamento último de la teoría del acto jurídico es la autonomía de la voluntad.')],
  correcta='A',
  articulos='1545',
  objetivo='Evaluar si el alumno identifica la autonomía de la voluntad como fundamento de la teoría del acto jurídico.',
  respaldo=['I.1', 'I.5.1']),

 # T02.2 Consecuencias de la autonomía de la voluntad (0 exámenes: 2)
 dict(sub='T02.2',
  caso='Una tienda le envía a Carmen una tarjeta de crédito con una carta: "Si no la devuelve en 15 días, entenderemos que acepta el contrato y le cobraremos la mantención". Carmen guarda la tarjeta en un cajón.',
  enunciado='¿Quedó Carmen obligada a pagar la mantención?',
  opciones=[
   ('No: nadie está obligado a obligarse, y ella nunca aceptó.',
    'CORRECTO. Una consecuencia de la autonomía de la voluntad es que cada persona decide libremente si contrae una obligación o no. La tienda no puede imponerle a Carmen un contrato que ella no aceptó.'),
   ('No: el silencio solo vale como aceptación entre comerciantes.',
    SEMI + 'que las partes sean o no comerciantes no es el criterio: el silencio vale como manifestación de voluntad solo en casos excepcionales, y la tienda no puede imponérselo. Lo que falta aquí es la aceptación de Carmen.'),
   ('Sí: la tienda le dio un plazo, y Carmen no lo usó para rechazar.',
    'Incorrecto. Nadie está obligado a obligarse: el plazo que fija la tienda no convierte en aceptación la falta de respuesta.'),
   ('Sí: quien recibe una oferta debe responderla siempre.',
    'Incorrecto. Cada persona decide libremente si se obliga; no existe un deber de responder toda oferta.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno aplica la regla de que nadie está obligado a obligarse.',
  respaldo=['I.5.2']),

 dict(sub='T02.2',
  caso='Valeria tiene derecho a cobrarle a su hermano una deuda ya vencida. Le escribe que renuncia a cobrársela. Ninguna ley prohíbe esa renuncia.',
  enunciado='¿Vale la renuncia de Valeria?',
  opciones=[
   ('Sí: el derecho mira solo a su interés y ninguna ley lo prohíbe.',
    'CORRECTO. Una consecuencia de la autonomía es que cualquiera puede renunciar a lo suyo: un derecho establecido en beneficio propio puede renunciarse, mientras mire solo al interés individual del renunciante y la ley no lo prohíba (art. 12).'),
   ('Sí: cualquier derecho puede renunciarse, sin ningún límite legal.',
    SEMI + 'la renuncia tiene dos límites: el derecho debe mirar solo al interés del renunciante y la ley no debe prohibir su renuncia (art. 12).'),
   ('No: solo se renuncian los derechos que la ley autoriza expresamente.',
    'Incorrecto. La regla es la contraria: se puede renunciar libremente a los derechos propios, salvo que la ley lo prohíba (art. 12).'),
   ('No: la renuncia de un crédito solo vale si se hace por escritura pública.',
    'Incorrecto. La ley no exige esa forma: la renuncia de un derecho propio es un acto de la sola voluntad de su titular, dentro de los límites del art. 12.')],
  correcta='A',
  articulos='12',
  objetivo='Evaluar si el alumno aplica la regla del art. 12 sobre la renuncia de derechos.',
  respaldo=['I.5.2']),

 # T02.3 Límites: orden público y buenas costumbres (9 exámenes: 2)
 dict(sub='T02.3',
  caso='Gustavo le vende a Paula un auto que es de su suegro, sin que el suegro sepa nada.',
  enunciado='¿Qué efecto tiene esa venta respecto del suegro?',
  opciones=[
   ('Ninguno: le es inoponible, porque solo se puede disponer de lo propio.',
    'CORRECTO. Un límite de la autonomía de la voluntad es que solo se puede disponer de lo propio. Disponer de lo ajeno no perjudica al verdadero dueño: el acto le es inoponible (art. 1815).'),
   ('Ninguno: la venta es inexistente porque le falta el objeto.',
    SEMI + 'la venta tiene objeto (el auto). Simplemente no afecta al suegro, porque le es inoponible (art. 1815).'),
   ('Pierde el auto: la venta lo obliga como a cualquier persona.',
    'Incorrecto. Nadie puede disponer de lo ajeno con efecto contra el dueño: la venta le es inoponible.'),
   ('Pierde el auto, pero puede cobrarle después su valor a Gustavo.',
    'Incorrecto. El suegro no pierde el auto: la venta no lo perjudica, porque le es inoponible (art. 1815).')],
  correcta='A',
  articulos='1815',
  objetivo='Evaluar si el alumno sabe que la venta de lo ajeno es inoponible al dueño, como límite de la autonomía de la voluntad.',
  respaldo=['I.5.3']),

 dict(sub='T02.3',
  caso='Una empresa defiende una cláusula de sus contratos diciendo que nada puede ser contrario a las buenas costumbres si ninguna ley lo dice expresamente.',
  enunciado='¿Cómo describe la doctrina las buenas costumbres?',
  opciones=[
   ('Como los principios moralmente predominantes en una época.',
    'CORRECTO. Las buenas costumbres no tienen definición legal y funcionan como una variante del orden público. La doctrina las describe como los principios moralmente predominantes en una época, que incluyen, pero no se agotan en, la moral sexual.'),
   ('Como los principios morales predominantes, definidos en el art. 1461.',
    SEMI + 'el Código menciona las buenas costumbres, pero no las define. La descripción es de la doctrina.'),
   ('Como las reglas de moral sexual, iguales en todas las épocas.',
    'Incorrecto. Las buenas costumbres incluyen la moral sexual, pero no se agotan en ella, y dependen de la época.'),
   ('Como las conductas que cada ley prohíbe de forma expresa y detallada.',
    'Incorrecto. Las buenas costumbres son un límite aunque ninguna ley las defina ni enumere: son los principios morales predominantes de una época.')],
  correcta='A',
  articulos='1461',
  objetivo='Evaluar si el alumno conoce la descripción doctrinal de las buenas costumbres.',
  respaldo=['I.5.3']),

 # T03.1 Elementos esenciales (4 exámenes: 2)
 dict(sub='T03.1',
  caso='Ignacio, de 17 años, le vende sin autorización de nadie su consola de videojuegos a Bruno.',
  enunciado='¿Le falta a esa venta un elemento esencial?',
  opciones=[
   ('No: la capacidad no es esencial; su falta expone a la nulidad.',
    'CORRECTO. Los elementos esenciales generales son la voluntad, el objeto y la causa. Los demás requisitos del art. 1445, como la capacidad, no lo son: su ausencia no impide que el acto produzca efectos, solo lo deja expuesto a que se declare su nulidad.'),
   ('No: los mayores de 16 años son plenamente capaces para vender.',
    SEMI + 'Ignacio no es plenamente capaz. Aun así no falta un elemento esencial, porque la capacidad no lo es.'),
   ('Sí: la capacidad es un elemento esencial general de todo acto.',
    'Incorrecto. La doctrina identifica tres elementos esenciales generales: la voluntad, el objeto y la causa. La capacidad es un requisito distinto.'),
   ('Sí: un menor de edad no puede manifestar voluntad alguna en derecho.',
    'Incorrecto. Ignacio manifestó su voluntad; lo que le falta es capacidad, que no es un elemento esencial.')],
  correcta='A',
  articulos='1445',
  objetivo='Evaluar si el alumno sabe que la capacidad no es un elemento esencial y que su falta solo expone a la nulidad.',
  respaldo=['I.6.1']),

 dict(sub='T03.1',
  caso='Camilo le presta a su prima su bicicleta por un mes, y ella le paga $20.000 por usarla.',
  enunciado='¿Qué contrato celebraron?',
  opciones=[
   ('Un arrendamiento: el pago excluye siempre el comodato, que es gratuito.',
    'CORRECTO. La gratuidad es un elemento esencial específico del comodato (art. 2174). Si falta, el acto no se anula: degenera en otro diferente (art. 1444), aquí un arrendamiento (art. 1915).'),
   ('Un arrendamiento: todo préstamo de una cosa mueble es arriendo.',
    SEMI + 'el préstamo de uso gratuito es comodato. Hay arrendamiento porque se pactó un pago, que excluye la gratuidad esencial del comodato.'),
   ('Un comodato nulo, porque se pactó un pago por usar la bicicleta.',
    'Incorrecto. Cuando falta un elemento esencial específico, el acto degenera en otro diferente (art. 1444): no hay un comodato nulo, sino un arrendamiento.'),
   ('Un comodato: el pago es una retribución que no altera su gratuidad.',
    'Incorrecto. El pago por el uso excluye la gratuidad, que es esencial en el comodato: hay arrendamiento.')],
  correcta='A',
  articulos='1444, 1915, 2174',
  objetivo='Evaluar si el alumno sabe que la falta de un elemento esencial específico hace degenerar el acto en otro.',
  respaldo=['I.6.1']),

 # T03.2 Elementos de la naturaleza (3 exámenes: 2)
 dict(sub='T03.2',
  caso='Carolina compra un departamento en Iquique. El contrato no dice nada sobre los defectos ocultos de la propiedad. Meses después aparece una filtración que ya existía al momento de la venta y que ella no podía advertir.',
  enunciado='¿Responde el vendedor por ese defecto, si el contrato nada dice?',
  opciones=[
   ('Sí: es un elemento de la naturaleza, que rige en silencio.',
    'CORRECTO. La obligación de sanear los vicios redhibitorios (defectos ocultos) es un elemento de la naturaleza de la compraventa: la ley la incorpora cuando las partes guardan silencio (art. 1444).'),
   ('Sí: es un elemento esencial de la compraventa, que no puede faltar.',
    SEMI + 'el saneamiento no es esencial: las partes pueden excluirlo por pacto. Rige aquí porque es un elemento de la naturaleza y nada se dijo.'),
   ('No: solo responde si se pactó expresamente esa obligación.',
    'Incorrecto. Los elementos de la naturaleza no requieren cláusula: la ley los incorpora en silencio de las partes.'),
   ('No: lo que el contrato no menciona nunca forma parte de él.',
    'Incorrecto. Los elementos de la naturaleza forman parte del acto aunque el contrato no los mencione (art. 1444).')],
  correcta='A',
  articulos='1444',
  objetivo='Evaluar si el alumno sabe que los elementos de la naturaleza rigen sin cláusula.',
  respaldo=['I.6.2']),

 dict(sub='T03.2',
  caso='En la venta de un auto usado, las partes escriben: "El vendedor no responderá si un tercero reclama el auto como suyo".',
  enunciado='¿Vale esa cláusula?',
  opciones=[
   ('Sí: el saneamiento de la evicción es natural y es excluible.',
    'CORRECTO. La obligación de sanear la evicción es un elemento de la naturaleza de la compraventa. Como no es esencial, las partes pueden modificarla o eliminarla si lo pactan (art. 1444).'),
   ('Sí: las partes pueden excluir cualquier elemento del contrato.',
    SEMI + 'los elementos esenciales no pueden excluirse sin que el acto no produzca efecto o degenere en otro. Lo que sí puede excluirse son los de la naturaleza, como este.'),
   ('No: es un elemento esencial, y excluirlo anula la compraventa.',
    'Incorrecto. El saneamiento de la evicción es un elemento de la naturaleza, no esencial, y puede excluirse.'),
   ('No: solo la ley puede eximir al vendedor de esa obligación legal.',
    'Incorrecto. Los elementos de la naturaleza pueden modificarse o excluirse por la voluntad de las partes (art. 1444).')],
  correcta='A',
  articulos='1444',
  objetivo='Evaluar si el alumno sabe que los elementos de la naturaleza pueden excluirse por pacto.',
  respaldo=['I.6.2']),

 # T03.3 Elementos accidentales (2 exámenes: 2)
 dict(sub='T03.3',
  caso='Las partes de la venta de un piano pactan por escrito que la venta no se entenderá perfecta mientras no se firme escritura pública.',
  enunciado='¿Qué clase de elemento es esa cláusula?',
  opciones=[
   ('Accidental, y puede afectar la existencia misma de la venta.',
    'CORRECTO. Los elementos accidentales solo existen si las partes los agregan por cláusula expresa. Lo común es que afecten la eficacia, pero también pueden afectar la existencia del acto, como cuando se pacta que la venta de un mueble no se perfeccione sin escritura (art. 1802).'),
   ('Accidental, pero solo puede afectar la eficacia, como un plazo.',
    SEMI + 'los elementos accidentales también pueden afectar la existencia del acto, como esta cláusula (art. 1802).'),
   ('Esencial: la venta de un mueble exige siempre escritura pública.',
    'Incorrecto. La ley no exige escritura para vender un piano: la exigencia existe solo porque las partes la pactaron.'),
   ('De la naturaleza: la ley la incorpora en toda compraventa de muebles.',
    'Incorrecto. La ley no sobreentiende esta cláusula; solo existe porque las partes la agregaron. Es accidental.')],
  correcta='A',
  articulos='1802',
  objetivo='Evaluar si el alumno sabe que un elemento accidental puede afectar la existencia del acto.',
  respaldo=['I.6.3']),

 dict(sub='T03.3',
  caso='Una compraventa de una máquina agrícola dice que el precio se pagará seis meses después de la entrega.',
  enunciado='¿Qué clase de elemento es ese plazo?',
  opciones=[
   ('Accidental: la ley nunca lo agrega; existe porque se pactó.',
    'CORRECTO. Los elementos accidentales ni la ley los sobreentiende ni son necesarios para que el acto produzca efectos: solo existen si las partes los agregan por cláusula expresa. El plazo es uno de ellos.'),
   ('Accidental: todo lo que se escribe en un contrato lo es, por definición.',
    SEMI + 'también pueden escribirse elementos esenciales, como el precio. El plazo es accidental porque solo existe por cláusula expresa.'),
   ('De la naturaleza: toda compraventa lleva un plazo para pagar.',
    'Incorrecto. La ley no incorpora un plazo para pagar el precio; solo existe si las partes lo pactan.'),
   ('Esencial: sin un plazo para pagar el precio no hay compraventa.',
    'Incorrecto. La compraventa existe y produce efectos sin plazo; el plazo es accidental.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno identifica el plazo como elemento accidental.',
  respaldo=['I.6.3']),

 # T04.1 Doctrina de los requisitos de existencia y de validez (14 exámenes: 4). La primera en negativo.
 dict(sub='T04.1',
  caso='Tres ventas en Los Ángeles: Lucía, de 16 años, compra una bicicleta sin autorización de sus padres; Mario vende un auto que, sin que ninguno de los dos lo supiera, se había quemado entero esa madrugada; y Sonia vende su departamento firmando un documento privado con el comprador.',
  enunciado='Según la doctrina que distingue requisitos de existencia y de validez, ¿en cuál de estas ventas NO falta un requisito de existencia?',
  opciones=[
   ('La de Lucía: la capacidad es un requisito de validez, no de existencia.',
    'CORRECTO. Los requisitos de existencia son la voluntad, el objeto, la causa y, para algunos, las solemnidades de existencia. A la venta de Mario le falta el objeto y a la de Sonia la solemnidad (la escritura pública). La de Lucía nace, aunque expuesta a la nulidad.'),
   ('La de Lucía: los menores pueden comprar libremente cualquier mueble.',
    SEMI + 'Lucía es incapaz. No falta un requisito de existencia porque la capacidad es de validez: el acto nace, pero viciado.'),
   ('La de Mario: el auto existió hasta muy poco antes de la venta.',
    'Incorrecto. Lo que importa es que la cosa no existía al celebrarse la venta: falta el objeto, requisito de existencia.'),
   ('La de Sonia: para vender basta el acuerdo en la cosa y el precio.',
    'Incorrecto. La venta de un inmueble exige escritura pública, una solemnidad que para esta doctrina es requisito de existencia.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno distingue requisitos de existencia y de validez en hechos corrientes (pregunta en negativo).',
  respaldo=['I.7.1']),

 dict(sub='T04.1',
  caso='Patricio compra un terreno en Pucón creyendo que es urbano y se puede construir; resulta ser rural, y se prueba que eso fue lo que lo decidió a comprar.',
  enunciado='Para la doctrina que distingue requisitos de existencia y de validez, ¿qué sanción tiene la compra?',
  opciones=[
   ('Nulidad: hay voluntad, pero viciada, lo que es de validez.',
    'CORRECTO. Para esta doctrina, la voluntad es requisito de existencia, y la voluntad libre de vicios, de validez. Patricio quiso comprar, pero su voluntad está viciada por error: el acto nace, pero expuesto a la nulidad.'),
   ('Nulidad: toda falta de un requisito se sanciona siempre con nulidad.',
    SEMI + 'esa es la doctrina de los requisitos de eficacia. Para la que distingue, la nulidad corresponde aquí porque lo que falta es un requisito de validez.'),
   ('Inexistencia: una voluntad equivocada no es voluntad para el derecho.',
    'Incorrecto. Hay voluntad, aunque viciada. La falta de un requisito de validez no impide que el acto nazca.'),
   ('Ninguna: el error del comprador es solo su propio riesgo y descuido.',
    'Incorrecto. La voluntad libre de vicios es un requisito de validez, y su falta expone el acto a la nulidad.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la voluntad viciada es la falta de un requisito de validez.',
  respaldo=['I.7.1']),

 dict(sub='T04.1',
  caso='Germán y Alicia venden una casa en Curicó firmando un documento privado, aunque la ley exige escritura pública para ese acto.',
  enunciado='Para la doctrina que distingue requisitos de existencia y de validez, ¿qué le falta a la venta?',
  opciones=[
   ('De existencia: la solemnidad o, para otros, la voluntad.',
    'CORRECTO. Para esta doctrina, entre los requisitos de existencia están, para algunos, las solemnidades exigidas para la existencia de ciertos actos. Otros entienden que la solemnidad es la única forma en que la voluntad puede manifestarse: sin ella, falta la voluntad. Por ambos caminos, el acto no nace.'),
   ('De existencia: el precio, que debe constar en la escritura.',
    SEMI + 'el precio sí se fijó. Lo que falta es la solemnidad (o, para otros, la voluntad que solo puede manifestarse por ella).'),
   ('De validez: la venta nace, pero expuesta a la nulidad.',
    'Incorrecto. Si la solemnidad se exige para la existencia del acto, su falta impide que nazca.'),
   ('Nada: la escritura es solo un medio de prueba.',
    'Incorrecto. En la venta de una casa la escritura no es un medio de prueba, sino una solemnidad del acto.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la falta de la solemnidad de existencia es la falta de un requisito de existencia, con sus dos explicaciones.',
  respaldo=['I.7.1']),

 dict(sub='T04.1',
  caso='Dos contratos firmados en Valdivia: en uno, Marta se obliga a entregar "algo", sin ninguna otra precisión; en el otro, Damián se obliga a pagarle $3.000.000 a su primo a cambio de los derechos que al primo le corresponderán en la herencia de su madre, que está viva.',
  enunciado='Según la doctrina que distingue requisitos de existencia y de validez, ¿qué sanción tiene cada contrato?',
  opciones=[
   ('Inexistente el primero y nulo el segundo: falta objeto y falta licitud.',
    'CORRECTO. El objeto es un requisito de existencia: si falta, el acto no nace. Su licitud es un requisito de validez: el contrato de Damián tiene objeto, pero ilícito, y nace viciado, expuesto a la nulidad.'),
   ('Inexistente el primero y nulo el segundo: ambos pueden ratificarse.',
    SEMI + 'la inexistencia no se sanea, y la nulidad por objeto ilícito es absoluta, que no admite ratificación. La diferencia está en que falta el objeto en uno y su licitud en el otro.'),
   ('Los dos son nulos: el objeto y su licitud son requisitos de validez.',
    'Incorrecto. Para esta doctrina, el objeto es un requisito de existencia; solo su licitud es de validez.'),
   ('Los dos son inexistentes: a ambos les falta un objeto que la ley acepte.',
    'Incorrecto. El contrato de Damián tiene objeto, aunque ilícito: nace, pero viciado. No es lo mismo carecer de objeto que tener un objeto ilícito.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno distingue la falta de objeto (existencia) del objeto ilícito (validez).',
  respaldo=['I.7.1']),

 # T04.2 Doctrina de los requisitos de eficacia (0 exámenes: 1)
 dict(sub='T04.2',
  caso='Un abogado sostiene en un juicio que, como el Código nunca habla de la "existencia" de los actos, un contrato al que le falta la causa no puede ser inexistente.',
  enunciado='Según la doctrina en que se apoya el abogado, ¿qué sanción corresponde a ese contrato?',
  opciones=[
   ('La nulidad: todo requisito es de eficacia, y su falta siempre anula.',
    'CORRECTO. Para la doctrina de los requisitos de eficacia, el art. 1444 describe ineficacia y el 1445 no distingue existencia y validez. Todos los requisitos son condiciones de eficacia, y su ausencia termina siempre en nulidad, absoluta o relativa, nunca en inexistencia.'),
   ('La nulidad: aunque el Código sí distingue entre existencia y validez.',
    SEMI + 'el argumento central de esta doctrina es justamente que el Código no distingue entre existencia y validez.'),
   ('La inexistencia: el art. 1444 la establece como sanción expresa.',
    'Incorrecto. Para esta doctrina, el art. 1444 describe ineficacia, no inexistencia.'),
   ('La nulidad relativa: la falta de causa solo protege a la parte obligada.',
    'Incorrecto. Para esta doctrina, la falta de un requisito exigido en consideración a la naturaleza del acto, como la causa, se sanciona con nulidad absoluta.')],
  correcta='A',
  articulos='1444, 1445',
  objetivo='Evaluar si el alumno conoce la sanción que asigna la doctrina de los requisitos de eficacia.',
  respaldo=['I.7.2']),

 # T29.1 Condición: concepto y clasificaciones (3 exámenes: 2). La segunda en negativo.
 dict(sub='T29.1',
  caso='Eduardo firma un documento: "Le pagaré a Silvia $1.000.000 si quiero". En otro, le dona a Silvia su moto, reservándose el derecho de pedírsela de vuelta cuando quiera.',
  enunciado='¿Qué validez tienen las dos condiciones?',
  opciones=[
   ('Nula la del pago y válida la de la moto: ahí el derecho ya nació.',
    'CORRECTO. Las condiciones potestativas son válidas, salvo la suspensiva meramente potestativa del deudor: quien se obliga "si quiero" no manifiesta una voluntad seria de obligarse. La resolutoria del mismo tipo es válida, porque el derecho de Silvia ya nació y solo su extinción depende de Eduardo.'),
   ('Nula la del pago y válida la de la moto: lo gratuito se revoca.',
    SEMI + 'la donación de la moto vale con esa condición porque es resolutoria: el derecho nació, y solo su extinción depende de Eduardo.'),
   ('Las dos son nulas: ambas dependen de la mera voluntad de Eduardo.',
    'Incorrecto. Solo es nula la suspensiva meramente potestativa del deudor; la resolutoria del mismo tipo es válida.'),
   ('Las dos son válidas: toda condición potestativa es válida por igual.',
    'Incorrecto. La regla tiene una excepción: la condición suspensiva meramente potestativa del deudor, que es nula.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno distingue la condición suspensiva meramente potestativa del deudor (nula) de la resolutoria del mismo tipo (válida).',
  respaldo=['VI.A.2.4']),

 dict(sub='T29.1',
  caso='Cuatro actos con un plazo o una condición, en Temuco: Carla arrienda una oficina hasta diciembre; Javier le dona un auto a su sobrino si se titula; Ester acepta la herencia de su padre a contar del próximo año; y Mateo compra un terreno pagando el precio en un año.',
  enunciado='¿Cuál de estos actos NO admite una modalidad?',
  opciones=[
   ('La de Ester: la aceptación de una herencia no admite condición ni plazo.',
    'CORRECTO. Los actos patrimoniales admiten modalidades salvo norma expresa que lo impida, como la aceptación o repudiación de una herencia, que no puede sujetarse a condición ni a plazo (art. 1227).'),
   ('La de Ester: los actos entre parientes no admiten modalidades.',
    SEMI + 'la donación de Javier también es entre parientes y admite condición. Lo que lo impide en el caso de Ester es una norma expresa (art. 1227).'),
   ('La de Javier: las donaciones no pueden sujetarse a una condición.',
    'Incorrecto. La donación es un acto patrimonial y admite modalidades, salvo que una norma lo prohíba.'),
   ('La de Carla: el arriendo no admite un plazo que le ponga término.',
    'Incorrecto. El plazo extintivo es habitual en el arriendo: marca el momento hasta el cual duran sus efectos.')],
  correcta='A',
  articulos='1227',
  objetivo='Evaluar si el alumno sabe qué actos no admiten modalidades, con hechos corrientes (pregunta en negativo).',
  respaldo=['VI', 'VI.B.3.4']),

 # T29.2 Estados y efectos de la condición (0 exámenes: 2)
 dict(sub='T29.2',
  caso='Ricardo se obliga a pagarle a Daniela $2.000.000 si ella gana un concurso de piano. Antes de que se conozca el resultado, Ricardo le paga por error.',
  enunciado='¿Puede Ricardo pedir que le devuelvan lo pagado?',
  opciones=[
   ('Sí: siempre puede repetirlo, mientras la condición no se cumpla.',
    'CORRECTO. Mientras la condición suspensiva está pendiente, el derecho todavía no existe, y todo lo que se haya pagado antes de cumplirse puede repetirse mientras no se cumpla (art. 1485).'),
   ('Sí: lo pagado antes de tiempo siempre se devuelve, sin límite.',
    SEMI + 'la repetición procede mientras la condición no se cumpla; si Daniela gana el concurso, ya no. Y lo pagado antes de un plazo no se devuelve (art. 1495).'),
   ('No: lo pagado antes del cumplimiento queda firme y no se devuelve.',
    'Incorrecto. Lo pagado antes de cumplirse la condición suspensiva puede repetirse mientras no se cumpla (art. 1485).'),
   ('No: Daniela ya tenía el derecho desde que se firmó el acuerdo.',
    'Incorrecto. Bajo condición suspensiva el derecho no nace mientras la condición está pendiente; Daniela solo tiene un derecho eventual.')],
  correcta='A',
  articulos='1485, 1495',
  objetivo='Evaluar si el alumno aplica la repetición de lo pagado bajo condición suspensiva pendiente.',
  respaldo=['VI.A.3.1', 'VI.B.4.1']),

 dict(sub='T29.2',
  caso='Olga le dona a su ahijado un velero con la condición de que se lo devuelva si deja de vivir en la costa. Cinco años después, él se muda a Santiago.',
  enunciado='¿Qué efecto tiene la mudanza?',
  opciones=[
   ('Se cumplió una condición resolutoria: debe restituir el velero.',
    'CORRECTO. Es una condición resolutoria: el ahijado tenía el derecho desde la donación, y al cumplirse el hecho el derecho se extingue con efecto retroactivo. Debe restituirse lo recibido bajo esa condición (art. 1487).'),
   ('Debe restituir el velero: se cumplió una condición suspensiva.',
    SEMI + 'la condición es resolutoria: el derecho existía desde la donación y lo que depende del hecho es su extinción.'),
   ('Ninguno: la donación ya produjo sus efectos y es definitiva.',
    'Incorrecto. Mientras la condición resolutoria está pendiente el acto produce sus efectos, pero cumplida, el derecho se extingue y hay que restituir.'),
   ('Solo deja de usarlo desde ahora, sin tener que devolverlo a Olga.',
    'Incorrecto. La condición resolutoria cumplida opera retroactivamente y obliga a restituir lo recibido (art. 1487).')],
  correcta='A',
  articulos='1487',
  objetivo='Evaluar si el alumno aplica los efectos de la condición resolutoria cumplida.',
  respaldo=['VI.A.3.2', 'VI.A.2.3']),

 # T29.3 Plazo (0 exámenes: 2)
 dict(sub='T29.3',
  caso='Andrea debe pagarle a Tomás $500.000 el 1 de diciembre. Le paga el 1 de octubre, convencida de que ya era el día del pago.',
  enunciado='¿Puede Andrea pedir que le devuelvan lo pagado?',
  opciones=[
   ('No: lo pagado antes del plazo no está sujeto a restitución.',
    'CORRECTO. El plazo suspensivo no afecta el nacimiento del derecho, solo su ejercicio: el derecho de Tomás existía desde el principio. Por eso lo pagado antes de vencer el plazo no se restituye (art. 1495).'),
   ('No: lo que se paga por error nunca puede pedirse de vuelta.',
    SEMI + 'lo pagado antes de cumplirse una condición suspensiva sí puede repetirse (art. 1485). Aquí no, porque se trata de un plazo y el derecho ya existía.'),
   ('Sí: lo pagado antes del plazo puede repetirse, por regla general.',
    'Incorrecto. Esa es la regla de la condición suspensiva (art. 1485). Lo pagado antes del plazo no se restituye (art. 1495).'),
   ('Sí: el derecho de Tomás recién nacía el 1 de diciembre próximo.',
    'Incorrecto. El plazo no afecta la existencia del derecho, que existía desde que se contrajo la deuda; solo su exigibilidad.')],
  correcta='A',
  articulos='1485, 1495',
  objetivo='Evaluar si el alumno aplica la regla de lo pagado antes del plazo (art. 1495).',
  respaldo=['VI.B.2', 'VI.B.4.1']),

 dict(sub='T29.3',
  caso='Felipe recibe un préstamo de dinero de su tío y se obliga a devolverlo "cuando pueda". Pasan los años y no paga.',
  enunciado='Si no se ponen de acuerdo, ¿quién fija el plazo para pagar?',
  opciones=[
   ('El juez: la ley se lo permite expresamente en este caso.',
    'CORRECTO. El juez solo puede fijar un plazo cuando una ley se lo permite para un caso puntual, como cuando se pactó que el mutuario pagaría cuando le fuera posible (art. 2201).'),
   ('El juez: puede fijar plazos en cualquier obligación que estime.',
    SEMI + 'el juez solo fija plazos cuando una ley se lo permite expresamente; fuera de esos casos, se limita a interpretar plazos vagos u oscuros (art. 1494).'),
   ('Nadie: Felipe paga cuando quiera, porque así se pactó con su tío.',
    'Incorrecto. La ley permite al juez fijar el plazo cuando se pactó pagar cuando fuera posible (art. 2201).'),
   ('El tío: el acreedor es quien fija siempre la fecha de pago.',
    'Incorrecto. El acreedor no puede fijar por sí solo el plazo; en este caso lo fija el juez (art. 2201).')],
  correcta='A',
  articulos='1494, 2201',
  objetivo='Evaluar si el alumno sabe cuándo el juez puede fijar un plazo.',
  respaldo=['VI.B.3.3']),

 # T29.4 Modo (3 exámenes: 2)
 dict(sub='T29.4',
  caso='Don Eugenio deja en su testamento a su sobrina un terreno en Linares "con la obligación de construir en él una plaza para el barrio".',
  enunciado='¿Cuándo adquiere la sobrina el terreno?',
  opciones=[
   ('Desde luego: el modo no suspende la adquisición de la cosa asignada.',
    'CORRECTO. La obligación de aplicar lo asignado a un fin especial es un modo, y el modo no suspende la adquisición de la cosa asignada (art. 1089). La sobrina adquiere desde ya, pero queda obligada a construir la plaza.'),
   ('Desde luego: no hay ninguna carga que deba cumplir después.',
    SEMI + 'sí hay una carga: el modo no suspende la adquisición, pero obliga a cumplirlo.'),
   ('Al terminar la plaza: hasta entonces la asignación está suspendida.',
    'Incorrecto. Eso sería una condición suspensiva. El modo no suspende la adquisición (art. 1089).'),
   ('Solo si construye: la plaza es una condición suspensiva.',
    'Incorrecto. El propio art. 1089 dice que aplicar lo asignado a un fin especial es un modo y no una condición suspensiva.')],
  correcta='A',
  articulos='1089',
  objetivo='Evaluar si el alumno sabe que el modo no suspende la adquisición del derecho.',
  respaldo=['VI.C.1']),

 dict(sub='T29.4',
  caso='Doña Teresa deja en su testamento a su nieto una parcela en Olmué "para que construya ahí su casa y viva tranquilo". El testamento no dice nada más. El nieto vende la parcela.',
  enunciado='¿Qué consecuencia tiene que el nieto no construya su casa en la parcela?',
  opciones=[
   ('Ninguna: el modo en su solo beneficio no lo obliga (art. 1092).',
    'CORRECTO. Si el modo está establecido únicamente en beneficio del propio asignatario, no genera ninguna obligación, salvo que se haya pactado cláusula resolutoria (art. 1092).'),
   ('Ninguna: el incumplimiento de un modo nunca tiene consecuencias.',
    SEMI + 'quien se beneficia con un modo puede exigir su cumplimiento ante los tribunales. Aquí no hay consecuencias porque el modo beneficia solo al nieto.'),
   ('Pierde la parcela: todo modo lleva cláusula resolutoria.',
    'Incorrecto. La cláusula resolutoria no se presume: si el testador no la expresa, la asignación no la lleva (art. 1090).'),
   ('Debe pagarles a los herederos el valor de la parcela.',
    'Incorrecto. El modo en beneficio exclusivo del asignatario no lo obliga, y sin cláusula resolutoria no hay restitución (arts. 1090 y 1092).')],
  correcta='A',
  articulos='1090, 1092',
  objetivo='Evaluar si el alumno aplica la regla del modo en beneficio exclusivo del asignatario.',
  respaldo=['VI.C.3']),
]

# Las tres opciones no correctas se redactaron en el orden [semi correcta, incorrecta, incorrecta]:
# se rotan según el número del ítem, para que la semi correcta no quede siempre en la misma letra.
for _n, _it in enumerate(ITEMS):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _k = (_n * 2) % 3
    _ops = _ops[_k:] + _ops[:_k]
    _ops.insert(_i, _ok)
    _it['opciones'] = _ops

POSICION = 'CDCABDBDADACABBADDBBDCAACCBDCA'
assert len(POSICION) == len(ITEMS)
for _it, _destino in zip(ITEMS, POSICION):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _ops.insert('ABCD'.index(_destino), _ok)
    _it['opciones'], _it['correcta'] = _ops, _destino

INFORME = dict(
 titulo='Discriminación MC · Tanda 7: Capítulo I y modalidades',
 puntos=[
  ('La teoría en el Código (I.2)', 'Construcción doctrinal.'),
  ('Hechos jurídicos (I.3)', 'Simple hecho material (en negativo); acto y negocio jurídico.'),
  ('Concepto de acto jurídico (I.4)', 'Intención real y seria; voluntad y ley como causas.'),
  ('Autonomía de la voluntad (I.5)', 'Art. 1545; fundamento; nadie está obligado a obligarse; renuncia (art. 12); cosa ajena; buenas costumbres.'),
  ('Elementos del acto (I.6)', 'Capacidad no esencial; degeneración del comodato; naturales en silencio y excluibles; accidentales que afectan la existencia; el plazo.'),
  ('Requisitos (I.7)', 'Existencia o validez (en negativo); voluntad viciada; solemnidad; falta de objeto frente a objeto ilícito; doctrina de la eficacia.'),
  ('Modalidades y condición (VI y VI.A)', 'Meramente potestativa del deudor; actos que no admiten modalidad (en negativo); repetición de lo pagado; resolutoria cumplida.'),
  ('Plazo (VI.B)', 'Lo pagado antes del plazo; plazo judicial.'),
  ('Modo (VI.C)', 'No suspende; modo en beneficio del asignatario.'),
 ],
 cobertura=[],
 revisar=[],
 avisos=[],
 redundancia='',
)
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]

# Datos del informe (agregados al armar la tanda 7)
INFORME['revisar'] = [('aj-mc-157', 'En negativo: ¿cuál NO es un acto jurídico? Las cuatro conductas tienen efectos jurídicos (comprar pan, testar, chocar por descuido, aceptar una herencia), así que no se descarta ninguna sin saber derecho.'), ('aj-mc-173', 'En negativo: ¿en cuál NO falta un requisito de existencia? Una menor que compra, un auto que se quemó sin que nadie lo supiera, una venta por documento privado.'), ('aj-mc-179', 'En negativo: ¿cuál NO admite una modalidad? Un arriendo, una donación, una aceptación de herencia y una compra, todos con plazo o condición.'), ('aj-mc-163', 'Tarjeta enviada con "si no la devuelve, acepta": se resuelve con "nadie está obligado a obligarse" (el silencio es del tema 6).'), ('aj-mc-168', 'Comodato que degenera en arrendamiento por el pago: es la misma estructura del ejemplo del manual (no hay otra forma de mostrarlo), con otro escenario.'), ('aj-mc-169', 'Defecto oculto de un departamento: el saneamiento rige en silencio. No se preguntan los requisitos del vicio redhibitorio.'), ('aj-mc-176', 'Falta de objeto frente a objeto ilícito. La semi correcta dice que ambos se ratifican (la nulidad absoluta no se ratifica).'), ('aj-mc-178', 'Condición suspensiva meramente potestativa del deudor y resolutoria del mismo tipo.'), ('aj-mc-182', 'Pago antes del plazo (art. 1495). La semi correcta dice que lo pagado por error nunca se devuelve.'), ('aj-mc-185', 'Modo en beneficio exclusivo del asignatario (art. 1092).')]
INFORME['avisos'] = ['<b>Tanda 7, Capítulo I y modalidades:</b> concepto de acto jurídico y hechos jurídicos (tema 1), autonomía de la voluntad (tema 2), elementos del acto (tema 3), requisitos de existencia y de validez (tema 4) y modalidades (tema 29). 114 preguntas nuevas entre los cuatro tipos, más 6 del borrador del 7 de octubre reescritas. Este informe es el de un tipo; los otros están en la página índice de la tanda.', '<b>Las clasificaciones de los actos (tema 5) no están aquí:</b> van en la tanda 8, con el fraude a la ley, según el calendario.', '<b>Cantidad:</b> 4 en el único subtema con 10 o más exámenes (requisitos de existencia y de validez, 14) y 2 en el resto, salvo 1 en los cuatro subtemas muy chicos (la teoría del acto en el Código, hechos jurídicos, acto y negocio jurídico, doctrina de los requisitos de eficacia). 30 por tipo, contando las del borrador.', '<b>Revisión de 1 de cada 3:</b> la lista "Qué revisar" tiene 10 de las de este informe. Con lo que encuentres hago una pasada por las 120.', '<b>Escenarios propios:</b> ningún caso usa los ejemplos del manual ni los nombres de sus personajes (don Pato y su huerto, el quincho del Nacho, la Coni y el Kevin, la Vale y el Mati, la carpa del tío Hernán, la Jose y el Tomi, el Kike y el Lucas, el tío Walter, Gonzalo y la Antonia, Bastián y la Fernanda, la estatua, las escuelas, Camila, Constanza, la sobrina de don Hernán, el lago Llanquihue, el Maxi y el Pipe). Donde el punto admite una sola estructura (el préstamo gratuito que pasa a ser arriendo porque se paga, la permuta que las partes llaman compraventa), el escenario es otro, pero la estructura es la del manual.', '<b>Puntos discutidos presentados como tales:</b> el propósito del acto jurídico (jurídico o práctico), la solemnidad como requisito aparte o como forma de la voluntad, y las dos doctrinas sobre los requisitos (existencia y validez, o solo eficacia). La condición suspensiva meramente potestativa del deudor va como "nula, según la jurisprudencia", sin citar artículos que el manual no trae.', '<b>Fronteras:</b> los argumentos del Código sobre la inexistencia y sus diferencias con la nulidad son del tema 20 (tanda 10), y los efectos de la condición resolutoria tácita, de la resolución (tema 27); aquí no se preguntan.', '<b>Tres preguntas en negativo</b> (<code>aj-mc-157</code>, <code>173</code> y <code>179</code>), como pediste: todos los hechos parecen actos corrientes, y lo que distingue a la correcta tiene que saberlo la alumna.', '<b>Posición de la correcta:</b> 8 en A, 7 en B, 7 en C y 8 en D. La semi correcta también rota (7, 8, 8 y 7), de modo que cada letra tiene la conclusión correcta en 15 de 30.', '<b>Pistas de forma controladas:</b> la correcta es la opción más larga en 8 de 30 (por azar serían 7 u 8), y "siempre", "nunca", "solo", "todo" y "cualquier" aparecen también en opciones correctas.']
INFORME['redundancia'] = 'Dentro de este tipo, ninguna pregunta repite el punto de otra. Entre tipos sí hay puntos repetidos, por la decisión del 28 de noviembre.'
