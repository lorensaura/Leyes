# Evaluación de Acto Jurídico, tanda 8: Clasificaciones de los actos jurídicos (tema 5) y Fraude a
# la ley (tema 26). Discriminación MC.
# Mismos criterios y cantidades que lote_aplic8.py. Las tres MC del borrador del 2026-10-07 son de
# este tema (aj-mc-001, principales y accesorios; aj-mc-002, unilaterales y bilaterales; aj-mc-003,
# gratuitos y onerosos) y se reescriben en lote_mc9p.py con el formato actual: cuentan en la
# cantidad, así que esos tres subtemas llevan aquí una sola nueva. Aquí van 19; total 22.
# Criterios de lote_mc8.py: el caso da hechos y no calificaciones; distractores que son errores
# jurídicos reales; en cada pregunta una opción llega a la conclusión correcta por una razón
# equivocada (la "semi correcta"), y su letra también rota; todas las opciones con el mismo formato
# "Conclusión: razón"; paridad de extensión; palabras absolutas repartidas entre correctas e
# incorrectas.
# Preguntas en negativo (unas pocas por tanda, Laura 2026-11-29): tres, en unilaterales y
# bilaterales (¿cuál NO es un contrato?), administración y disposición (¿para cuál NO necesita
# autorización judicial?) y consensuales y reales (¿cuál NO necesita la entrega de una cosa?). Todos
# los hechos parecen actos corrientes, y lo que distingue a la correcta tiene que saberlo la alumna.
# La posición de la correcta se reparte al final con POSICION: las opciones se redactan con la
# correcta primero y después [semi correcta, incorrecta, incorrecta].
#
# Formato de cada ítem: el mismo de lote_mc1.py.
TABLA = 'Discriminación MC'
PREFIJO = 'aj-mc'

SEMI = 'Incorrecto. Llega a la conclusión correcta por una razón equivocada: '

ITEMS = [
 # T05.01 Unilaterales, bilaterales y plurilaterales (2 exámenes: 2; la otra es aj-mc-002). En negativo.
 dict(sub='T05.01',
  caso='En una misma tarde en Arica, Nora celebra cuatro actos con su vecino Lautaro: le compra su bicicleta; le paga los $200.000 del precio; le arrienda su bodega por seis meses; y le dona su colección de discos, que él acepta.',
  enunciado='¿Cuál de estos actos NO es un contrato?',
  opciones=[
   ('El pago: extingue una obligación, y no crea ninguna nueva.',
    'CORRECTO. Todo acto bilateral es una convención, y solo es contrato la convención dirigida a crear obligaciones. El pago del precio extingue la obligación que nació de la compraventa: es una convención, pero no un contrato. La compraventa, el arriendo y la donación aceptada crean obligaciones: son contratos.'),
   ('El pago: es un acto unilateral de quien paga el precio.',
    SEMI + 'el pago es un acto bilateral, una convención. No es contrato porque extingue una obligación en vez de crearla.'),
   ('La donación: solo obliga a Nora, así que es unilateral.',
    'Incorrecto. Que solo obligue a la donante la hace un contrato unilateral (art. 1439), pero sigue siendo un contrato: crea una obligación.'),
   ('El arriendo: no le transfiere a Lautaro el dominio de la bodega.',
    'Incorrecto. Para ser contrato no hace falta transferir el dominio: basta que la convención cree obligaciones, y el arriendo las crea para ambas partes.')],
  correcta='A',
  articulos='1439',
  objetivo='Evaluar si el alumno sabe que la convención que extingue una obligación, como el pago, no es un contrato (pregunta en negativo).',
  respaldo=['I.8.1']),

 # T05.02 Patrimoniales y de familia (0 exámenes: 1)
 dict(sub='T05.02',
  caso='Antes de casarse en Valparaíso, Josefa y Andrés firman un documento en que acuerdan que, si alguno de los dos quiere terminar el matrimonio, bastará con que se lo comunique al otro por escrito.',
  enunciado='¿Qué valor tiene esa cláusula para terminar el matrimonio?',
  opciones=[
   ('Ninguno: en un acto de familia, los efectos siempre los fija la ley.',
    'CORRECTO. El matrimonio es un acto de familia: regula el estado de las personas dentro del núcleo familiar. En esos actos la voluntad de los particulares solo decide si el acto se celebra; sus efectos los fija directamente la ley.'),
   ('Ninguno: las cláusulas firmadas antes del matrimonio nunca valen.',
    SEMI + 'no es una cuestión de fecha. La cláusula no vale porque en un acto de familia la voluntad solo decide si se celebra, y la ley fija sus efectos.'),
   ('Plena: rige la autonomía de la voluntad, como en cualquier contrato.',
    'Incorrecto. En los actos de familia la voluntad tiene un rol acotado: decide si se celebra el acto, pero no sus efectos.'),
   ('Plena, siempre que se haya firmado ante un notario público.',
    'Incorrecto. La forma del documento no cambia nada: los efectos de un acto de familia los fija la ley.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que en los actos de familia la voluntad solo decide si se celebran y la ley fija sus efectos.',
  respaldo=['I.8.2']),

 # T05.03 Gratuitos y onerosos (1 examen: 2; la otra es aj-mc-003)
 dict(sub='T05.03',
  caso='Tres préstamos en Talca: Elena le presta a su sobrino $1.000.000 sin intereses; un banco le presta a Elena $10.000.000 con un interés anual; y Elena le presta a una vecina su máquina de coser por un mes, sin cobrarle nada.',
  enunciado='¿Cuáles de estos préstamos son actos gratuitos?',
  opciones=[
   ('El del sobrino y el de la máquina: solo una parte obtiene ventaja.',
    'CORRECTO. En el acto gratuito solo una parte recibe la ventaja, sin dar nada equivalente a cambio: así ocurre con el préstamo sin interés y con el comodato. El préstamo del banco es oneroso: ambas partes se benefician (art. 1440).'),
   ('El del sobrino y el de la máquina: en ambos se le presta a un pariente.',
    SEMI + 'la vecina no es pariente, y el parentesco no decide la clasificación: lo que importa es que solo una parte recibe una ventaja.'),
   ('Los tres: quien pide prestado siempre debe devolver lo recibido.',
    'Incorrecto. Devolver lo recibido no es una ventaja para quien presta. El préstamo del banco es oneroso porque el banco recibe intereses.'),
   ('Solo el del sobrino: en el de la máquina hay que devolverla.',
    'Incorrecto. Que haya que restituir la cosa no quita la gratuidad: en el préstamo sin pago de la máquina, igual que en el del sobrino, solo una parte obtiene ventaja.')],
  correcta='A',
  articulos='1440',
  objetivo='Evaluar si el alumno identifica los actos gratuitos por el criterio del beneficio de una sola parte.',
  respaldo=['I.8.3']),

 # T05.04 Administración y disposición (0 exámenes: 2). En negativo.
 dict(sub='T05.04',
  caso='Claudia es tutora de su sobrina Emilia, de 12 años (la tutora administra los bienes de la niña, que no puede hacerlo por sí misma). En un mismo mes quiere: hipotecar la casa que Emilia heredó de sus padres; vender el violín de la madre de Emilia, que la niña guarda con cariño; dejar en prenda las joyas de la familia para conseguir un préstamo; y contratar con $900.000 de Emilia un seguro contra incendio para esa misma casa.',
  enunciado='¿Para cuál de estos actos NO necesita autorización judicial?',
  opciones=[
   ('Contratar el seguro: es un gasto que conserva el patrimonio.',
    'CORRECTO. Contratar el seguro es un acto de administración: aunque cueste dinero, conserva el patrimonio. El tutor puede y debe administrar los bienes de su pupilo (art. 391). Para hipotecar, y para vender o empeñar muebles de valor o de afección, necesita autorización judicial previa (art. 393).'),
   ('Contratar el seguro: la tutora puede gastar libremente el dinero.',
    SEMI + 'la tutora no puede gastar libremente: necesita autorización para disponer. El seguro no la requiere porque es un acto de administración, que conserva el patrimonio.'),
   ('Vender el violín: es un mueble, y solo los inmuebles se protegen.',
    'Incorrecto. El art. 393 también exige autorización judicial para vender los muebles de valor o de afección del pupilo.'),
   ('Dejar las joyas en prenda: así no salen del patrimonio.',
    'Incorrecto. Empeñar los muebles de valor también requiere autorización judicial previa (art. 393): es un acto de disposición.')],
  correcta='A',
  articulos='391, 393',
  objetivo='Evaluar si el alumno distingue los actos de administración, que el tutor hace solo, de los de disposición que exigen autorización judicial (pregunta en negativo).',
  respaldo=['I.8.4']),

 dict(sub='T05.04',
  caso='El techo de la casa de don Fidel, que está declarado en interdicción, se llueve. Su curadora, Estela (la persona que administra sus bienes), dice que no lo hará reparar mientras un juez no la autorice, porque la reparación cuesta $3.000.000 del dinero de don Fidel.',
  enunciado='¿Necesita Estela autorización judicial para hacer reparar el techo?',
  opciones=[
   ('No: reparar es administrar, y eso el curador puede hacerlo solo.',
    'CORRECTO. Reparar el techo conserva el patrimonio de don Fidel: es un acto de administración. El curador puede y debe administrar los bienes de su pupilo (art. 391); la autorización judicial se exige para disponer, como enajenar o hipotecar (art. 393).'),
   ('No: la autorización solo se pide cuando el gasto supera cierto monto.',
    SEMI + 'la ley no fija un monto. Lo que decide es la clase de acto: reparar es administrar, y eso el curador puede y debe hacerlo (art. 391).'),
   ('Sí: todo gasto del dinero del pupilo disminuye su patrimonio.',
    'Incorrecto. Es de disposición el acto que disminuye el patrimonio; reparar el techo lo conserva, así que es de administración.'),
   ('Sí: el curador no puede actuar sin el juez en ningún caso.',
    'Incorrecto. El curador puede y debe administrar por sí solo (art. 391); el juez solo debe autorizar los actos de disposición que señala el art. 393.')],
  correcta='A',
  articulos='391, 393',
  objetivo='Evaluar si el alumno sabe que reparar es un acto de administración y que el curador puede y debe administrar sin autorización.',
  respaldo=['I.8.4']),

 # T05.05 Entre vivos y por causa de muerte (2 exámenes: 1)
 dict(sub='T05.05',
  caso='Don Orlando le pide a su amigo Saúl que, el día que él muera, retire de su departamento las cartas de su juventud y se las entregue a su primer amor. Saúl acepta el encargo (un mandato).',
  enunciado='¿Cómo se clasifica este mandato según la distinción entre actos entre vivos y por causa de muerte?',
  opciones=[
   ('Por causa de muerte: necesita esa muerte para producir efectos.',
    'CORRECTO. Un acto es por causa de muerte si necesita la muerte de su autor o de una de las partes para producir sus efectos. Así ocurre con un mandato pensado para ejecutarse después de que muera el mandante.'),
   ('Por causa de muerte: todo acto relacionado con una muerte lo es.',
    SEMI + 'no basta que el acto tenga que ver con una muerte: lo que decide es que necesite de ella para producir sus efectos.'),
   ('Entre vivos: al celebrarlo, las dos partes estaban vivas y sanas.',
    'Incorrecto. El testamento también lo otorga una persona viva. El criterio no es quién celebra el acto, sino si necesita la muerte para producir efectos.'),
   ('Entre vivos: solo el testamento es un acto por causa de muerte.',
    'Incorrecto. El testamento es el acto por causa de muerte por excelencia (art. 999), pero no el único: también lo es el mandato pensado para ejecutarse después de la muerte del mandante.')],
  correcta='A',
  articulos='999',
  objetivo='Evaluar si el alumno aplica el criterio de la clasificación a un mandato pensado para después de la muerte del mandante.',
  respaldo=['I.8.5']),

 # T05.06 Solemnes y no solemnes (0 exámenes: 2)
 dict(sub='T05.06',
  caso='Andrea le vende su piano a Simón, y acuerdan por escrito que la venta "no quedará perfecta sin escritura pública". No la firman nunca, pero Simón paga el precio y Andrea le entrega el piano. Un mes después, Andrea pide que se lo devuelva.',
  enunciado='¿Puede Andrea pedir la devolución del piano por falta de escritura?',
  opciones=[
   ('No: al pagar y entregar sin escritura, la renunciaron.',
    'CORRECTO. La escritura es una solemnidad voluntaria: la ley no la exige para vender un mueble, y las partes se la impusieron (art. 1802). Omitida una solemnidad voluntaria, el acto puede igual producir efectos si las partes actúan de un modo que implique renunciar a ella, como pagar y entregar.'),
   ('No: las partes nunca pueden exigir solemnidades que la ley no impone.',
    SEMI + 'las partes sí pueden imponerse solemnidades voluntarias (art. 1802). La venta produce efectos porque, al pagar y entregar, renunciaron a ella.'),
   ('Sí: toda solemnidad omitida acarrea la nulidad absoluta del acto.',
    'Incorrecto. Eso vale para las solemnidades legales exigidas para la validez (art. 1682). Una solemnidad voluntaria puede renunciarse con la conducta de las partes.'),
   ('Sí: una solemnidad pactada por las partes ya no puede renunciarse.',
    'Incorrecto. La solemnidad voluntaria la pactaron las partes en su interés, y pueden renunciarla, incluso tácitamente, como aquí al pagar y entregar.')],
  correcta='A',
  articulos='1682, 1802',
  objetivo='Evaluar si el alumno sabe que la solemnidad voluntaria omitida no impide los efectos si las partes la renuncian con su conducta.',
  respaldo=['I.8.6']),

 dict(sub='T05.06',
  caso='Rafael le vende a Viviana un terreno en Los Andes por $30.000.000. Firman un documento privado ante dos testigos, ella paga y él le entrega el terreno. Nunca otorgan escritura pública.',
  enunciado='¿Qué sanción corresponde a esta venta?',
  opciones=[
   ('No vale: es nula absolutamente o inexistente, según la postura.',
    'CORRECTO. La compraventa de un inmueble es solemne: debe constar en escritura pública. Si la solemnidad se exige para la validez, el acto es nulo absolutamente (art. 1682); si se exige para la existencia, es inexistente o nulo absolutamente, según la postura frente a la inexistencia.'),
   ('No vale: es nula relativamente, porque protege solo al vendedor.',
    SEMI + 'la omisión de la escritura pública, exigida en consideración a la naturaleza del acto, no produce nulidad relativa: produce nulidad absoluta o inexistencia, según la postura.'),
   ('Vale: la entrega del terreno y el pago suplen la escritura pública.',
    'Incorrecto. Solo la solemnidad voluntaria admite que las partes la renuncien con su conducta; la escritura pública de la venta de un inmueble la exige la ley.'),
   ('Vale entre las partes, aunque no se pueda probar ante terceros.',
    'Incorrecto. La escritura pública no es aquí una formalidad de prueba: es una solemnidad. Sin ella, la venta es nula absolutamente o inexistente, según la postura.')],
  correcta='A',
  articulos='1682',
  objetivo='Evaluar si el alumno conoce la sanción de omitir la escritura en la compraventa de un inmueble, con la discusión sobre la inexistencia.',
  respaldo=['I.8.6']),

 # T05.07 Consensuales y reales (0 exámenes: 2)
 dict(sub='T05.07',
  caso='El martes, Priscila le promete a su compañero de oficina prestarle gratis su kayak el fin de semana, y él acepta. El viernes, Priscila se arrepiente y no se lo entrega.',
  enunciado='¿Llegó a perfeccionarse el comodato del kayak?',
  opciones=[
   ('No: es un acto real, y nunca hubo entrega del kayak.',
    'CORRECTO. El comodato es un acto real: además de la voluntad, necesita la entrega de la cosa para perfeccionarse (art. 1443). Sin entrega, no hubo comodato.'),
   ('No: un préstamo gratuito no obliga a quien lo promete.',
    SEMI + 'que sea gratuito no impide que haya contrato: el comodato es gratuito y obliga. No se perfeccionó porque es real y faltó la entrega.'),
   ('Sí: bastó el acuerdo del martes, como en todo contrato.',
    'Incorrecto. Eso ocurre en los actos consensuales. El comodato es real: necesita la entrega de la cosa.'),
   ('Sí: la entrega es solo cumplimiento del contrato.',
    'Incorrecto. En los actos reales la entrega no es cumplimiento, sino un requisito para que el acto se perfeccione.')],
  correcta='A',
  articulos='1443',
  objetivo='Evaluar si el alumno sabe que el comodato es un acto real que no se perfecciona sin la entrega.',
  respaldo=['I.8.7']),

 # En negativo.
 dict(sub='T05.07',
  caso='Cuatro acuerdos de Benito en Linares: le presta $500.000 a su hermana, que se los devolverá en junio; le deja su perro a una vecina para que se lo cuide durante sus vacaciones; le entrega su reloj a un prestamista en garantía de un préstamo; y le arrienda su departamento a un amigo, a quien le entrega las llaves ese mismo día.',
  enunciado='¿Cuál de estos acuerdos NO necesita la entrega de una cosa para perfeccionarse?',
  opciones=[
   ('El arriendo: todo arriendo se perfecciona por el solo acuerdo.',
    'CORRECTO. El arrendamiento es un acto consensual: se perfecciona por el solo consentimiento. El préstamo de dinero (mutuo), el cuidado del perro (depósito) y el reloj en garantía (prenda) son actos reales: necesitan la entrega de la cosa (art. 1443).'),
   ('El arriendo: entregar las llaves no es entregar el departamento.',
    SEMI + 'que se entreguen las llaves no es lo que decide: el arriendo es consensual, y se perfecciona por el solo consentimiento, haya o no entrega.'),
   ('El préstamo: el dinero se entiende entregado al firmar el pagaré.',
    'Incorrecto. El mutuo es un acto real: se perfecciona con la entrega efectiva del dinero, no con la firma de un documento.'),
   ('La prenda: el reloj solo garantiza la deuda, no se presta.',
    'Incorrecto. La prenda es un acto real: necesita la entrega de la cosa empeñada.')],
  correcta='A',
  articulos='1443',
  objetivo='Evaluar si el alumno distingue el arriendo, consensual, del mutuo, el depósito y la prenda, que son reales (pregunta en negativo).',
  respaldo=['I.8.7']),

 # T05.08 Puros y simples y sujetos a modalidad (0 exámenes: 1)
 dict(sub='T05.08',
  caso='Dos hermanos compran juntos un auto, y pactan con el vendedor que cada uno responderá por el total del precio, de modo que el vendedor podrá cobrarle todo a cualquiera de los dos. El contrato no tiene plazo, condición ni carga alguna.',
  enunciado='¿Es este un acto puro y simple?',
  opciones=[
   ('No, para la doctrina: la solidaridad es una modalidad.',
    'CORRECTO. Las modalidades más conocidas son la condición, el plazo y el modo, pero la doctrina también trata como modalidades a la representación y la solidaridad, porque igualmente alteran el efecto normal del acto.'),
   ('No: toda compra entre varias personas está sujeta a modalidad.',
    SEMI + 'la pluralidad de compradores no basta: lo que altera el efecto normal del acto es la solidaridad pactada.'),
   ('Sí: las únicas modalidades son la condición, el plazo y el modo.',
    'Incorrecto. Son las más conocidas, pero la doctrina también trata como modalidades a la representación y la solidaridad.'),
   ('Sí: sus efectos nacen de inmediato, y eso es suficiente.',
    'Incorrecto. Además de nacer de inmediato, los efectos del acto puro y simple duran indefinidamente sin que nada los module, y la solidaridad los altera.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la doctrina trata la solidaridad como modalidad, de modo que el acto no es puro y simple.',
  respaldo=['I.8.8']),

 # T05.10 Principales y accesorios (1 examen: 2; la otra es aj-mc-001)
 dict(sub='T05.10',
  caso='Olga garantizó con hipoteca sobre su parcela un préstamo que le dio una cooperativa. Hoy paga la última cuota, y la cooperativa le dice que la hipoteca "sigue vigente, porque es un contrato distinto del préstamo".',
  enunciado='¿Qué ocurre con la hipoteca una vez pagado el préstamo?',
  opciones=[
   ('Se extingue: lo accesorio siempre sigue la suerte de lo principal.',
    'CORRECTO. La hipoteca es un acto accesorio de garantía: no subsiste sin la obligación que asegura. Extinguida la deuda por el pago, se extingue también la hipoteca, porque lo accesorio sigue la suerte de lo principal.'),
   ('Se extingue: las hipotecas duran solo lo que pacten las partes.',
    SEMI + 'la hipoteca no se extingue aquí por un plazo pactado, sino porque se extinguió la deuda que garantizaba: lo accesorio sigue la suerte de lo principal.'),
   ('Subsiste: es un contrato distinto e independiente del préstamo.',
    'Incorrecto. Es un acto distinto, pero accesorio: necesita del préstamo para subsistir.'),
   ('Subsiste: lo principal sigue la suerte de lo accesorio.',
    'Incorrecto. Es al revés: lo accesorio sigue la suerte de lo principal, y no lo principal la de lo accesorio.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno aplica la regla de que lo accesorio sigue la suerte de lo principal.',
  respaldo=['I.8.10']),

 # T05.11 Constitutivos, declarativos y traslaticios (0 exámenes: 2)
 dict(sub='T05.11',
  caso='Tres primos heredaron de su abuela, en partes iguales, un departamento y dos estacionamientos en Iquique. En la partición, el departamento se le adjudica a Inés, y un estacionamiento a cada uno de los otros dos.',
  enunciado='¿Cómo se clasifica la partición según su efecto sobre los derechos?',
  opciones=[
   ('Declarativa: concreta en bienes la cuota de cada primo.',
    'CORRECTO. La partición no transfiere nada entre los comuneros: solo transforma sus cuotas indivisas en partes concretas, como si cada uno hubiera tenido siempre, desde el origen de la comunidad, lo que terminó recibiendo.'),
   ('Declarativa: es un acto que el juez declara en una sentencia.',
    SEMI + 'el nombre no viene de quién la haga: es declarativa porque reconoce una situación que ya existía, sin transferir nada.'),
   ('Traslaticia: los otros dos primos le transfieren a Inés su parte.',
    'Incorrecto. La partición no transfiere nada entre los comuneros: es un acto declarativo.'),
   ('Constitutiva: crea un derecho de dominio que antes no existía.',
    'Incorrecto. Los primos ya eran dueños en común; la partición solo concreta lo que a cada uno le correspondía.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno clasifica la partición como acto declarativo.',
  respaldo=['I.8.11']),

 dict(sub='T05.11',
  caso='Cuatro hermanos heredaron un fundo cuando murió su padre, en 2018. En 2025 hacen la partición, y el fundo completo se le adjudica a Lidia.',
  enunciado='¿Desde cuándo se entiende que Lidia es la única dueña del fundo?',
  opciones=[
   ('Desde 2018: la partición opera con efecto retroactivo.',
    'CORRECTO. La partición es un acto declarativo, y los actos declarativos suelen operar retroactivamente: sus efectos se retrotraen al momento en que nació la relación jurídica, el origen de la comunidad, y no al momento en que se reconoció.'),
   ('Desde 2018: sus hermanos le vendieron sus cuotas ese año.',
    SEMI + 'no hubo ninguna venta: la partición no transfiere nada entre los comuneros. Lidia es dueña desde 2018 porque la partición es declarativa y opera retroactivamente.'),
   ('Desde 2025: los actos producen efectos desde que se celebran.',
    'Incorrecto. Los actos declarativos, como la partición, suelen operar retroactivamente: sus efectos se retrotraen al origen de la comunidad.'),
   ('Desde 2025: sus hermanos le transfirieron sus cuotas ese año.',
    'Incorrecto. La partición no transfiere nada entre los comuneros: es un acto declarativo, y opera retroactivamente.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno aplica el efecto retroactivo de la partición.',
  respaldo=['I.8.11']),

 # T05.12 Instantáneos, de ejecución diferida y de tracto sucesivo (0 exámenes: 1)
 dict(sub='T05.12',
  caso='Un club deportivo contrata a una empresa de aseo para que limpie su sede todas las semanas durante dos años, a cambio de un pago mensual.',
  enunciado='¿Cómo se clasifica este contrato según su duración en el tiempo?',
  opciones=[
   ('De tracto sucesivo: las obligaciones nacen y se extinguen periódicamente.',
    'CORRECTO. En los actos de tracto sucesivo las obligaciones nacen y se extinguen periódicamente mientras dura el acto, como en el arrendamiento: cada semana de aseo y cada pago mensual son prestaciones que se renuevan, período tras período.'),
   ('De tracto sucesivo: es un contrato que dura más de un año.',
    SEMI + 'no es la extensión del plazo lo que decide: lo es que las obligaciones nazcan y se extingan periódicamente.'),
   ('De ejecución instantánea: cada limpieza se cumple en el día.',
    'Incorrecto. En la ejecución instantánea los efectos se cumplen de una vez y el vínculo se extingue; aquí la relación se renueva período tras período.'),
   ('De ejecución diferida: se cumple dentro de un plazo pactado.',
    'Incorrecto. Aquí no se cumple progresivamente un mismo efecto: las obligaciones nacen y se extinguen periódicamente, semana a semana y mes a mes.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno identifica un contrato de tracto sucesivo.',
  respaldo=['I.8.12']),

 # T05.13 Típicos y atípicos (3 exámenes: 2)
 dict(sub='T05.13',
  caso='Una agricultora de Paine y una viña firman un contrato que la ley no regula: la agricultora cede por diez años el uso de una ladera de su fundo, la viña planta y cuida las parras, y la uva se reparte por mitades.',
  enunciado='¿Qué valor tiene este contrato?',
  opciones=[
   ('Vale como cualquier otro, si respeta el orden público y las buenas costumbres.',
    'CORRECTO. Es un acto atípico o innominado. Mientras se ajusten a las normas generales sobre actos y declaraciones de voluntad, al orden público y a las buenas costumbres, los actos innominados valen tanto como cualquier otro, por la autonomía de la voluntad.'),
   ('Vale, porque se parece a un arriendo y se le aplican sus reglas.',
    SEMI + 'no vale por parecerse a un acto típico, sino por la autonomía de la voluntad: los actos atípicos valen por sí mismos si respetan las normas generales, el orden público y las buenas costumbres.'),
   ('Es nulo: los particulares solo pueden celebrar contratos que la ley regula.',
    'Incorrecto. Los actos atípicos surgen de la creatividad de los particulares y valen en aplicación del principio de la autonomía de la voluntad.'),
   ('Solo valdrá cuando el legislador lo regule expresamente en una ley.',
    'Incorrecto. Un acto atípico puede volverse típico si el legislador lo regula, pero no necesita esa regulación para valer.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que el acto atípico vale, dentro de sus límites, por la autonomía de la voluntad.',
  respaldo=['I.8.13']),

 dict(sub='T05.13',
  caso='Una alumna lee que cierto contrato, con un nombre muy conocido, está regulado en detalle por la ley de un país vecino, pero en Chile ninguna ley lo regula.',
  enunciado='¿Cómo se clasifica ese contrato en Chile?',
  opciones=[
   ('Atípico: la ley chilena no lo configuró con caracteres propios.',
    'CORRECTO. Es típico el acto que la ley configuró expresamente, dándole caracteres propios. Tener un nombre no basta, y un mismo acto puede ser típico en un país y atípico en otro. Si el legislador chileno lo regula más adelante, se volverá típico.'),
   ('Atípico: pero se le aplica la ley extranjera que lo regula.',
    SEMI + 'la ley de otro país no rige un contrato chileno por el solo hecho de regularlo: es atípico porque la ley chilena no lo configuró con caracteres propios.'),
   ('Típico: tiene un nombre conocido, y eso lo hace nominado.',
    'Incorrecto. Que tenga un nombre no es, en rigor, lo que decide la clasificación: importa que la ley lo haya configurado con caracteres propios.'),
   ('Típico: la costumbre comercial lo regula aunque no haya ley chilena.',
    'Incorrecto. Es típico el contrato que la ley configura con caracteres propios; que la práctica o la costumbre lo conozcan no lo convierte en típico.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la tipicidad depende de la regulación de cada ordenamiento y no del nombre.',
  respaldo=['I.8.13']),

 # T26.1 Fraude a la ley (1 examen: 2)
 dict(sub='T26.1',
  caso='Una alumna debe explicar en qué se diferencian, para la mayoría de la doctrina, el acto en fraude a la ley y el acto simulado.',
  enunciado='¿Cuál es la diferencia correcta?',
  opciones=[
   ('El fraudulento es real y querido; el simulado, solo apariencia.',
    'CORRECTO. Para la mayoría de la doctrina son figuras autónomas: la simulación es solo una apariencia, un velo sobre la realidad, mientras que el fraude a la ley consiste en actos reales, efectivamente queridos y realizados, que combinados terminan burlando la ley.'),
   ('El fraudulento es real y querido; el simulado siempre es ilícito.',
    SEMI + 'la simulación puede ser lícita; es el fraude a la ley el que es siempre ilícito. La diferencia de fondo es que el acto fraudulento es real y efectivamente querido.'),
   ('Ninguna: ambos esconden un acto que las partes no quieren.',
    'Incorrecto. Para la mayoría son figuras autónomas: en el fraude a la ley los actos son reales y efectivamente queridos.'),
   ('El fraudulento viola la ley de frente; el simulado respeta su letra.',
    'Incorrecto. Es al revés: el fraudulento respeta la letra de la ley y contraría su espíritu, violándola de forma indirecta; el simulado ilícito la viola directamente.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno distingue el fraude a la ley de la simulación por la realidad del acto.',
  respaldo=['IV.F.4.1']),

 dict(sub='T26.1',
  caso='Fermín sabe que sus acreedores lo van a demandar y, para que no le embarguen nada, le regala a su hermana sus acciones en una sociedad, y ella sabe por qué lo hace. No hay ningún procedimiento concursal abierto contra Fermín (el juicio que reúne a todos los acreedores de un deudor insolvente).',
  enunciado='¿Qué sanción corresponde a esa donación frente a los acreedores?',
  opciones=[
   ('Inoponibilidad: la donación vale, pero no afecta a los acreedores.',
    'CORRECTO. No hay una sanción única para el fraude. En el fraude a los acreedores, mientras no se abra un concurso, el espíritu general de la legislación apunta a la inoponibilidad, sobre todo el art. 2468, que consagra la acción pauliana. Abierto el concurso, la sanción pasa a ser la nulidad (arts. 1578 Nº 3 y 2467).'),
   ('Inoponibilidad: es la única sanción que el Código prevé para el fraude.',
    SEMI + 'no hay una sanción única: según la hipótesis, el acto fraudulento puede ser inoponible, nulo o dar derecho a indemnización. Aquí es inoponible porque no hay concurso abierto.'),
   ('Nulidad absoluta: todo acto en fraude a la ley es siempre nulo.',
    'Incorrecto. La nulidad corresponde al fraude a los acreedores una vez abierto el concurso (arts. 1578 Nº 3 y 2467); antes, la legislación apunta a la inoponibilidad.'),
   ('Ninguna: la donación, mirada por separado, es un acto lícito.',
    'Incorrecto. Que el acto sea en sí lícito es justamente un requisito del fraude a la ley; eso no impide sancionarlo.')],
  correcta='A',
  articulos='1578 Nº 3, 2467, 2468',
  objetivo='Evaluar si el alumno sabe que el fraude a los acreedores sin concurso se sanciona con la inoponibilidad.',
  respaldo=['IV.F.5', 'IV.F.3']),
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

POSICION = 'BDACDBCADBACDBDACBA'
assert len(POSICION) == len(ITEMS)
for _it, _destino in zip(ITEMS, POSICION):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _ops.insert('ABCD'.index(_destino), _ok)
    _it['opciones'], _it['correcta'] = _ops, _destino

INFORME = dict(
 titulo='Discriminación MC · Tanda 8: Clasificaciones y fraude a la ley',
 puntos=[
  ('Unilaterales, bilaterales y plurilaterales (I.8.1)', 'El pago no es contrato (en negativo).'),
  ('Patrimoniales y de familia (I.8.2)', 'La ley fija los efectos del matrimonio.'),
  ('Gratuitos y onerosos (I.8.3)', 'Préstamos gratuitos y oneroso.'),
  ('Administración y disposición (I.8.4)', 'Qué necesita autorización (en negativo); reparar es administrar.'),
  ('Entre vivos y por causa de muerte (I.8.5)', 'Mandato para después de la muerte.'),
  ('Solemnes y no solemnes (I.8.6)', 'Solemnidad voluntaria renunciada; sanción de la legal omitida.'),
  ('Consensuales y reales (I.8.7)', 'Comodato sin entrega; el arriendo frente a tres reales (en negativo).'),
  ('Puros y simples y sujetos a modalidad (I.8.8)', 'Solidaridad como modalidad.'),
  ('Principales y accesorios (I.8.10)', 'Extinción de la hipoteca.'),
  ('Constitutivos, declarativos y traslaticios (I.8.11)', 'Partición declarativa y retroactiva.'),
  ('Ejecución instantánea, diferida y tracto sucesivo (I.8.12)', 'Contrato de tracto sucesivo.'),
  ('Típicos y atípicos (I.8.13)', 'Validez del atípico; tipicidad según cada ordenamiento.'),
  ('Fraude a la ley (IV.F)', 'Diferencia con la simulación; sanción del fraude a los acreedores.'),
 ],
 cobertura=[],
 revisar=[],
 avisos=[],
 redundancia='',
)
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]

# Datos del informe (agregados al armar la tanda 8)
INFORME['revisar'] = [('aj-mc-186', 'En negativo: ¿cuál NO es un contrato? Compra, pago del precio, arriendo y donación aceptada; la correcta es el pago.'), ('aj-mc-189', 'En negativo: ¿para cuál NO necesita autorización judicial la tutora? Hipotecar, vender un mueble de afección, dejar joyas en prenda y contratar con dinero de la niña un seguro contra incendio (la correcta: un gasto que conserva el patrimonio, para que no se elija por parecer inofensivo).'), ('aj-mc-195', 'En negativo: ¿cuál NO necesita la entrega de una cosa? Mutuo, depósito, prenda y arriendo; en los cuatro hay entrega (el arriendo, con las llaves), para que no se adivine leyendo.'), ('aj-mc-193', 'Terreno vendido por documento privado: la correcta presenta la sanción como discutida.'), ('aj-mc-196', 'Solidaridad pactada: el acto no es puro y simple para la doctrina.'), ('aj-mc-203', 'Fraude a la ley frente a la simulación: pregunta conceptual, sin caso con hechos.'), ('aj-mc-204', 'Fraude a los acreedores sin concurso: inoponibilidad. La semi correcta dice que es la única sanción.')]
INFORME['avisos'] = ['<b>Tanda 8, Clasificaciones y fraude a la ley:</b> las trece clasificaciones de los actos jurídicos (tema 5) y el fraude a la ley (tema 26). 82 preguntas nuevas entre los cuatro tipos, más las 6 del borrador del 7 de octubre reescritas, 88 en total. Este informe es el de un tipo; los otros están en la página índice de la tanda.', '<b>Cantidad:</b> ningún subtema llega a 10 exámenes, así que el techo es 2 por tipo; llevan 1 los cuatro subtemas de un párrafo o menos (patrimoniales y de familia, entre vivos y por causa de muerte, puros y simples y sujetos a modalidad, instantáneos, diferidos y de tracto sucesivo). Por eso la tanda tiene 88 y no las 110 a 135 del calendario: llenar ese número obligaba a repetir.', '<b>Actos causales y abstractos (I.8.9) no lleva preguntas nuevas:</b> el manual solo define y remite a la causa, y la tanda 4 ya tiene 2 preguntas de actos abstractos en cada tipo (tema 16). Una más repetía esas.', '<b>El fraude a la ley lleva 2 por tipo</b>, aunque la sección es larga: es un solo subtema y salió en 1 de los 81 exámenes.', '<b>Revisión de 1 de cada 3:</b> la lista "Qué revisar" tiene 7 de las de este informe. Con lo que encuentres hago una pasada por las 88.', '<b>Escenarios propios:</b> ningún caso usa los ejemplos del manual (las hermanas Fuentealba y el tío Checho, los primos Soto y el furgón, la tía Chela y los gatos, el caso Bauffremont, el caso Mandel, el tío Lucho, el Gastón y la Antonia, la venta por interpósita persona entre cónyuges) ni los nombres de sus personajes.', '<b>Puntos discutidos presentados como tales:</b> la sanción de la solemnidad de existencia (inexistencia o nulidad absoluta, según la postura), la sanción del fraude a la ley en los casos que la ley no normó y el elemento intencional del fraude.', '<b>Fronteras:</b> las formalidades en sí son del tema 17 (tanda 9), la causa y los actos abstractos del tema 16 (tanda 4), las modalidades en detalle del tema 29 (tanda 7: por eso aquí no se pregunta el modo frente a la condición) y la simulación del tema 24 (tanda 10: el fraude se compara con ella solo desde el fraude). La relación del fraude con la causa ilícita ya está en la tanda 4.', '<b>Palabras clave del criterio, no solo de la etiqueta:</b> en las clasificaciones es fácil aprobar nombrando las dos categorías ("oneroso", "bilateral"). Donde se pudo, las palabras clave piden el criterio (partes y no personas, centro de interés, beneficio de ambas, necesita de otro para subsistir).', '<b>Tres preguntas en negativo</b> (<code>aj-mc-186</code>, <code>189</code> y <code>195</code>): todos los hechos parecen actos corrientes, y lo que distingue a la correcta tiene que saberlo la alumna.', '<b>Posición de la correcta</b> (contando las 3 del borrador): 6 en A, 5 en B, 5 en C y 6 en D. La semi correcta también rota (6, 5, 7 y 4).', '<b>Pistas de forma controladas:</b> la correcta es la opción más larga en 5 de 22 (por azar serían 5 o 6), y "siempre", "solo", "todo", "nunca" y "cualquier" aparecen también en opciones correctas.']
INFORME['redundancia'] = 'Dentro de este tipo, ninguna pregunta repite el punto de otra ni el de las tres del borrador (aj-mc-001, la fianza como caución; aj-mc-002, partes y personas; aj-mc-003, la renta vitalicia como aleatorio). Entre tipos sí hay puntos repetidos, por la decisión del 28 de noviembre.'
