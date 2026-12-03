# Evaluación de Acto Jurídico, tanda 9: Voluntad (tema 6), formación del consentimiento (tema 7),
# capacidad (tema 12) y formalidades (tema 16). Discriminación MC.
# Mismos criterios y cantidades que lote_aplic9.py (31). Criterios de lote_mc8.py y lote_mc9.py:
# el caso da hechos y no calificaciones; distractores que son errores jurídicos reales; en cada
# pregunta una opción llega a la conclusión correcta por una razón equivocada (la "semi
# correcta"), y su letra también rota; todas las opciones con el formato "Conclusión: razón";
# paridad de extensión; palabras absolutas repartidas entre correctas e incorrectas.
# Tres preguntas en negativo: la forma expresa que exige la ley (T06.2), el autocontrato del
# mandatario (T07.6) y la sanción de las incapacidades particulares (T13.4).
# No se repite lo que este tipo ya preguntó: el art. 465 con el intervalo lúcido (aj-mc-010), la
# omisión de una formalidad habilitante como causal de nulidad relativa (tanda 1), el disipador
# interdicto frente al demente (tanda 2), la venta de un terreno por documento privado
# (aj-mc-193) y la solemnidad voluntaria (tanda 8).
# La posición de la correcta se reparte al final con POSICION: las opciones se redactan con la
# correcta primero y después [semi correcta, incorrecta, incorrecta].
#
# Formato de cada ítem: el mismo de lote_mc1.py.
TABLA = 'Discriminación MC'
PREFIJO = 'aj-mc'

SEMI = 'Incorrecto. Llega a la conclusión correcta por una razón equivocada: '

ITEMS = [
 # T06.1 (1)
 dict(sub='T06.1',
  caso='Irene cena en la casa de Wladimir, en Arica, y elogia mucho una lámpara antigua del comedor. Al despedirla en la puerta, Wladimir le dice, como dicen muchos anfitriones: "Está a tu disposición, llévatela cuando quieras". Irene da las gracias. Una semana después vuelve con una caja y le pide la lámpara.',
  enunciado='¿Debe Wladimir entregarle la lámpara a Irene?',
  opciones=[
   ('No: su voluntad no fue seria, porque no buscaba producir efectos jurídicos.',
    'CORRECTO. La voluntad debe ser seria: quien la emite debe buscar producir efectos jurídicos. Ese propósito falta en la voluntad expresada por mera cortesía, en broma o con otra intención parecida, y si lo hay o no lo decide el juez en cada caso; una frase de despedida de un anfitrión no es una donación.'),
   ('No: las promesas hechas de palabra nunca obligan a quien las hace.',
    SEMI + 'la forma verbal no es el problema; muchos actos son consensuales. Lo que falta es una voluntad seria.'),
   ('Sí: hubo oferta y aceptación, así que la donación quedó perfecta.',
    'Incorrecto. No hubo oferta: la oferta exige una voluntad seria, y la de Wladimir fue de mera cortesía.'),
   ('Sí: la seriedad de la voluntad se presume, y Wladimir no probó lo contrario.',
    'Incorrecto. No hay una presunción general de seriedad: el juez la aprecia en cada caso, y una fórmula de cortesía la descarta.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno identifica una voluntad no seria expresada por cortesía.',
  respaldo=['II.A.2.1', 'II.A.3.2']),

 # T06.2 (2). En negativo.
 dict(sub='T06.2',
  caso='En un mismo mes, Delia: toma posesión de la casa que le dejó su tía y vende uno de los muebles heredados; empieza a gestionar el encargo que le hizo su hermano de cobrar unos arriendos; y firma junto a su hijo un pagaré por un préstamo al hijo, sin decir nada sobre cómo responde cada uno, y paga ella todas las cuotas.',
  enunciado='¿En cuál de estos casos la conducta de Delia NO basta para tener por manifestada la voluntad que se le atribuye?',
  opciones=[
   ('La solidaridad con su hijo: la ley exige siempre que se declare expresamente.',
    'CORRECTO. Por regla general la manifestación tácita vale como la expresa, pero la ley exige que la solidaridad se declare expresamente (art. 1511). Pagar todas las cuotas no la hace deudora solidaria.'),
   ('La solidaridad con su hijo: solo puede pactarse ante un notario público.',
    SEMI + 'la solidaridad no requiere notario; lo que exige la ley es que se declare expresamente.'),
   ('La aceptación de la herencia: la ley exige que se acepte por escrito.',
    'Incorrecto. La aceptación de la herencia admite la forma expresa y la tácita (art. 1241); tomar posesión y vender un bien heredado es una conducta concluyente.'),
   ('La aceptación del mandato: el mandatario siempre debe aceptar con palabras.',
    'Incorrecto. El mandato puede aceptarse tácitamente (art. 2124), y empezar a gestionar el encargo es aceptarlo.')],
  correcta='A', articulos='1241, 1511, 2124',
  objetivo='Evaluar si el alumno identifica un caso en que la ley exige manifestación expresa (pregunta en negativo).',
  respaldo=['II.A.2.2']),

 dict(sub='T06.2',
  caso='Anacleto le ofrece por carta a su vecino Celso venderle su bote en $3.000.000. Celso le responde: "Lo voy a pensar". Al día siguiente, Celso va a la caleta, mira el bote por todos lados y le saca fotos, sin decirle nada a Anacleto.',
  enunciado='¿Aceptó Celso la oferta?',
  opciones=[
   ('No: mirar y fotografiar el bote admite varias interpretaciones.',
    'CORRECTO. La manifestación tácita exige un hecho concluyente e inequívoco, que no admita más de una interpretación. Revisar el bote puede significar que todavía lo está pensando.'),
   ('No: la aceptación de una compraventa siempre debe ser expresa.',
    SEMI + 'la aceptación tácita produce los mismos efectos que la expresa (art. 103 C. de Comercio). Aquí falla porque la conducta es equívoca.'),
   ('Sí: su conducta revela interés, y la tácita vale como la expresa.',
    'Incorrecto. Es cierto que valen lo mismo, pero el interés no es aceptación: la conducta debe ser concluyente e inequívoca.'),
   ('Sí: al no rechazar la oferta, su silencio vale como aceptación.',
    'Incorrecto. El silencio, por sí solo, no es manifestación de voluntad, y Celso además había dicho que lo pensaría.')],
  correcta='A', articulos='103 C. de Comercio',
  objetivo='Evaluar si el alumno distingue una conducta equívoca de una manifestación tácita concluyente.',
  respaldo=['II.A.2.2', 'II.A.3.2']),

 # T06.3 (2)
 dict(sub='T06.3',
  caso='Ofelia, que vive en Antofagasta, le escribe al estudio de Gilberto, contador en Santiago que lleva la contabilidad de empresas, para encargarle la declaración anual de impuestos de su negocio, que vence en tres días. Gilberto le contesta ese mismo día que no toma el encargo. No hace nada más, y Ofelia, que estaba de viaje, termina pagando una multa.',
  enunciado='¿Tenía Gilberto alguna obligación respecto del encargo?',
  opciones=[
   ('Sí: aunque se excusara, debía tomar las medidas conservativas urgentes.',
    'CORRECTO. Quienes por su profesión u oficio se encargan de negocios ajenos deben declarar pronto si aceptan el encargo de una persona ausente, y aun cuando se excusen, deben tomar las providencias conservativas urgentes que requiera el negocio (art. 2125).'),
   ('Sí: su silencio valió como aceptación, y debía hacer la declaración.',
    SEMI + 'Gilberto no guardó silencio: rechazó el encargo. Su obligación viene de las providencias urgentes que exige la ley aun al que se excusa.'),
   ('No: al excusarse a tiempo, quedó libre de toda obligación con Ofelia.',
    'Incorrecto. La excusa evita que el silencio valga como aceptación, pero no lo libera de las providencias conservativas urgentes (art. 2125).'),
   ('No: la negativa expresa nunca obliga a quien no aceptó un encargo.',
    'Incorrecto. La ley impone al profesional que se excusa el deber de tomar las providencias conservativas urgentes (art. 2125).')],
  correcta='A', articulos='2125',
  objetivo='Evaluar si el alumno sabe que el profesional que se excusa de un encargo debe tomar las providencias conservativas urgentes.',
  respaldo=['II.A.2.2']),

 dict(sub='T06.3',
  caso='Fidel es heredero de su padrino. Otro heredero lo hace citar ante el juez para que declare si acepta o repudia la herencia, y Fidel queda constituido en mora de declarar. Fidel no dice nada.',
  enunciado='¿Qué efecto tiene el silencio de Fidel?',
  opciones=[
   ('Se entiende que repudia: la ley le da al silencio ese valor en este caso.',
    'CORRECTO. El asignatario constituido en mora de declarar si acepta o repudia se entiende que repudia (art. 1233). Es una excepción legal a la regla de que el silencio no es manifestación de voluntad, y en sentido inverso a la aceptación.'),
   ('Se entiende que repudia: quien calla, en derecho, siempre rechaza.',
    SEMI + 'la regla general es que quien calla no dice sí ni dice no. Aquí el silencio vale como repudio porque la ley lo dispone.'),
   ('Se entiende que acepta: quien calla otorga, y la herencia es un beneficio.',
    'Incorrecto. El que calla otorga no rige en derecho, y en este caso la ley le da al silencio el valor de repudio (art. 1233).'),
   ('Ninguno: el silencio no es manifestación de voluntad, sin excepciones.',
    'Incorrecto. La regla tiene excepciones: la ley, las partes y el juez. Esta es una legal (art. 1233).')],
  correcta='A', articulos='1233',
  objetivo='Evaluar si el alumno aplica la excepción legal del art. 1233, que da al silencio valor de repudio.',
  respaldo=['II.A.2.2']),

 # T07.1 (1)
 dict(sub='T07.1',
  caso='Rosendo le arrienda a Selma una bodega sin plazo fijo. El 2 de mayo firma una carta de desahucio (el aviso con que se pone término al arriendo) y la deja lista en su escritorio para enviarla. El 3 de mayo, antes de enviarla, se arrepiente y la rompe.',
  enunciado='¿Produjo algún efecto el desahucio?',
  opciones=[
   ('No: es un acto recepticio, y nunca llegó a conocimiento de Selma.',
    'CORRECTO. Los actos unilaterales recepticios solo se perfeccionan cuando llegan a conocimiento de la persona a quien van dirigidos, como el desahucio del arriendo de una cosa sin plazo fijo; hasta entonces pueden revocarse.'),
   ('No: el desahucio solo vale si lo notifica un tribunal de justicia.',
    SEMI + 'lo decisivo no es quién lo comunica, sino que, por ser recepticio, no se perfecciona hasta que llega a conocimiento de la destinataria.'),
   ('Sí: los actos unilaterales quedan perfectos con la sola declaración.',
    'Incorrecto. Eso vale para los no recepticios, como el testamento. El desahucio es recepticio.'),
   ('Sí: como en el testamento, basta declarar la voluntad en la forma legal.',
    'Incorrecto. El testamento es no recepticio; el desahucio, en cambio, necesita llegar a conocimiento de su destinataria.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno sabe que el acto unilateral recepticio no se perfecciona mientras no llega a conocimiento del destinatario.',
  respaldo=['II.A.3.1']),

 # T07.2 (2)
 dict(sub='T07.2',
  caso='La librería Altamira le envía a Pascual, cliente registrado, un aviso personal: "Para usted, la colección completa de una novelista chilena en $90.000". Cuando Pascual llega al local al día siguiente, la colección ya se vendió a otro cliente, y exige que le vendan una igual al mismo precio.',
  enunciado='¿Puede Pascual exigir el cumplimiento?',
  opciones=[
   ('No: esa oferta llevaba la condición implícita de que no se hubiera vendido.',
    'CORRECTO. La oferta a persona determinada hecha por anuncios lleva siempre una condición implícita: que al momento de la demanda los efectos no hayan sido enajenados, su precio no haya cambiado y existan en el domicilio del oferente (art. 105 inc. 2° C. de Comercio).'),
   ('No: las ofertas hechas por anuncios nunca obligan a quien las hace.',
    SEMI + 'lo que no obliga es la oferta indeterminada contenida en anuncios impresos (art. 105 inc. 1°). La dirigida a una persona determinada obliga, pero sujeta a la condición implícita.'),
   ('Sí: la oferta a persona determinada obliga siempre y sin condición.',
    'Incorrecto. Cuando se hace por anuncios, la ley le agrega una condición implícita (art. 105 inc. 2° C. de Comercio).'),
   ('Sí: la librería debía avisarle la venta, y no hacerlo la obliga a cumplir.',
    'Incorrecto. No hay ese deber de aviso: la condición implícita opera por sí sola al momento de la demanda.')],
  correcta='A', articulos='105 C. de Comercio',
  objetivo='Evaluar si el alumno aplica la condición implícita de la oferta a persona determinada hecha por anuncios.',
  respaldo=['II.A.3.2']),

 dict(sub='T07.2',
  caso='Natalia le ofrece por escrito a Bernardo venderle toda su cosecha de nueces. Bernardo, para tenerla lista, arrienda un galpón. Antes de que Bernardo conteste, Natalia le escribe que se arrepintió y que no le venderá. Al hacer la oferta no se había comprometido a esperar respuesta.',
  enunciado='¿Qué consecuencia tiene la retractación de Natalia?',
  opciones=[
   ('No hay contrato, pero debe indemnizar el galpón, salvo que cumpla.',
    'CORRECTO. La retractación tempestiva impide que se forme el contrato, pero obliga al proponente a indemnizar los gastos y perjuicios del destinatario; puede exonerarse cumpliendo el contrato propuesto (art. 100 C. de Comercio).'),
   ('No hay contrato, y debe indemnizar porque se retractó de mala fe.',
    SEMI + 'la ley no exige mala fe: la retractación tempestiva obliga siempre a indemnizar, por la seguridad del tráfico.'),
   ('Hay contrato: la oferta escrita no puede retirarse antes de la respuesta.',
    'Incorrecto. El proponente puede arrepentirse entre el envío de la propuesta y la aceptación, salvo que se haya comprometido a esperar (art. 99).'),
   ('No hay contrato, y Natalia queda libre de toda responsabilidad ante él.',
    'Incorrecto. La retractación tempestiva no sale gratis: debe indemnizar los gastos y perjuicios (art. 100).')],
  correcta='A', articulos='99 C. de Comercio, 100 C. de Comercio',
  objetivo='Evaluar si el alumno aplica los efectos de la retractación tempestiva.',
  respaldo=['II.A.3.2']),

 # T07.3 (2)
 dict(sub='T07.3',
  caso='Eugenia, que reside en Valdivia, le envía una oferta escrita a Horacio, que reside en Coyhaique. Horacio recibe la carta y contesta aceptando nueve días después; nada le impedía responder antes.',
  enunciado='¿Formó el consentimiento la aceptación de Horacio?',
  opciones=[
   ('Depende de si respondió a vuelta de correo, cosa que aprecia el juez.',
    'CORRECTO. Si el destinatario reside en otro lugar, debe aceptar a vuelta de correo (art. 98 C. de Comercio). La ley no define la expresión, y la Corte Suprema ha resuelto que los jueces del fondo aprecian prudencialmente, caso a caso, si se aceptó dentro de ese término.'),
   ('Depende: el plazo para aceptar lo fija siempre libremente el oferente.',
    SEMI + 'el oferente puede fijar un plazo, pero si no lo hace rige el legal: a vuelta de correo cuando las partes residen en lugares distintos.'),
   ('Sí: la oferta escrita puede aceptarse mientras el oferente no la retire.',
    'Incorrecto. La aceptación debe ser oportuna: vencido el plazo legal, la propuesta se tiene por no hecha (art. 98).'),
   ('No: la oferta escrita debe aceptarse dentro de veinticuatro horas.',
    'Incorrecto. Ese plazo rige cuando el destinatario reside en el mismo lugar que el proponente; aquí residen en ciudades distintas.')],
  correcta='A', articulos='98 C. de Comercio',
  objetivo='Evaluar si el alumno aplica el plazo de la oferta escrita a un destinatario que reside en otro lugar.',
  respaldo=['II.A.3.2']),

 dict(sub='T07.3',
  caso='Silvana le escribe a Ciro: "Te vendo la moto en $2.300.000 y el casco en $200.000; puedes llevarte lo que quieras". Ciro contesta de inmediato: "Te compro solo la moto".',
  enunciado='¿Se formó algún contrato?',
  opciones=[
   ('Sí, por la moto: la oferta era divisible y Ciro aceptó una de ellas.',
    'CORRECTO. Si el proponente quiso hacer una oferta divisible, se entiende que formuló varias ofertas distintas, y el consentimiento se forma respecto de las que se aceptaron. Silvana dejó claro que se podía comprar una sola cosa.'),
   ('Sí, por la moto: toda aceptación parcial forma contrato por lo aceptado.',
    SEMI + 'depende de la intención del proponente. Si la oferta hubiera sido indivisible, la aceptación parcial solo valdría como contraoferta.'),
   ('No: la aceptación parcial de una oferta nunca forma el consentimiento.',
    'Incorrecto. Si la oferta es divisible, el consentimiento se forma respecto de lo aceptado.'),
   ('No: la respuesta de Ciro es una contraoferta que Silvana debe aceptar.',
    'Incorrecto. Eso ocurriría si la oferta fuera indivisible. Aquí Silvana permitió comprar por separado.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno aplica el efecto de la aceptación parcial de una oferta divisible.',
  respaldo=['II.A.3.2']),

 # T07.4 (2)
 dict(sub='T07.4',
  caso='Estela le ofrece por correo electrónico a Gerardo comprarle su piano. Gerardo acepta por correo el 10 de marzo, pura y simplemente. El 12 de marzo, antes de haber leído la respuesta, Estela es declarada en interdicción por demencia.',
  enunciado='¿Se formó el contrato?',
  opciones=[
   ('Sí: quedó perfecto el 10 de marzo, cuando Gerardo dio su aceptación.',
    'CORRECTO. Chile sigue la teoría de la declaración: dada la contestación que aprueba pura y simplemente la propuesta, el contrato queda en el acto perfeccionado (art. 101 C. de Comercio). La incapacidad del proponente solo impide el contrato si ocurre antes de la aceptación.'),
   ('Sí: la incapacidad del oferente nunca impide que se forme el contrato.',
    SEMI + 'la incapacidad legal sobreviniente sí impide el contrato si ocurre antes de la aceptación (art. 101). Aquí ocurrió después.'),
   ('No: el contrato se forma cuando Estela conoce la aceptación.',
    'Incorrecto. Esa es la teoría del conocimiento, que el Código sigue solo en la donación. La regla general es la declaración.'),
   ('No: la incapacidad del proponente impide siempre el contrato.',
    'Incorrecto. Solo lo impide si ocurre antes de que se manifieste la aceptación (art. 101).')],
  correcta='A', articulos='101 C. de Comercio',
  objetivo='Evaluar si el alumno aplica la teoría de la declaración frente a una incapacidad del proponente posterior a la aceptación.',
  respaldo=['II.A.3.2']),

 dict(sub='T07.4',
  caso='Raquel, que reside en Rancagua, le ofrece por carta a Ernestina venderle un lote de vinos. Ernestina, que reside en La Serena, pero está trabajando un mes en Calama, contesta desde allá aceptando pura y simplemente. El contrato no fija domicilio.',
  enunciado='¿En qué lugar se entiende celebrado el contrato?',
  opciones=[
   ('En La Serena: se mira la residencia de quien aceptó la propuesta.',
    'CORRECTO. Si los interesados residen en lugares distintos, el contrato se entiende celebrado en el lugar de la residencia del que aceptó la propuesta (art. 104 C. de Comercio), no donde estaba al contestar.'),
   ('En La Serena: es el domicilio que Ernestina indicó en su carta.',
    SEMI + 'no importa lo que diga la carta: la ley mira la residencia del aceptante.'),
   ('En Calama: desde allí manifestó Ernestina su aceptación pura y simple.',
    'Incorrecto. El art. 104 mira la residencia del aceptante, no el lugar desde el que contestó.'),
   ('En Rancagua: se celebra donde reside quien hizo la oferta.',
    'Incorrecto. La ley elige la residencia del que acepta, no la del oferente.')],
  correcta='A', articulos='104 C. de Comercio',
  objetivo='Evaluar si el alumno aplica el art. 104 del Código de Comercio al lugar de formación del consentimiento.',
  respaldo=['II.A.3.2']),

 # T07.5 (2)
 dict(sub='T07.5',
  caso='Mientras negocian el arriendo de un local, Baldomero paga por su cuenta un estudio de mercado para decidir si le conviene arrendar. La negociación fracasa sin que nadie actúe de mala fe, y las partes no habían acordado nada sobre los gastos.',
  enunciado='¿Puede Baldomero cobrarle el estudio a la otra parte?',
  opciones=[
   ('No: lo hizo por su propia iniciativa y en su solo beneficio.',
    'CORRECTO. A falta de acuerdo, los gastos hechos durante las tratativas por iniciativa de una parte y en su propio beneficio no se reembolsan. Solo los que benefician a ambas pueden repetirse si hay enriquecimiento sin causa.'),
   ('No: en las negociaciones nunca se reembolsa gasto alguno.',
    SEMI + 'sí pueden repetirse los gastos que benefician a ambas partes, cuando hay enriquecimiento sin causa.'),
   ('Sí: todo gasto hecho con miras al contrato debe reembolsarse.',
    'Incorrecto. Se distingue según quién hizo el gasto y a quién beneficia; el que beneficia solo a quien lo hizo no se reembolsa.'),
   ('Sí: el fracaso de la negociación hace responsable a la otra parte.',
    'Incorrecto. El solo fracaso no genera responsabilidad; se exige además un retiro contrario a la buena fe.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno aplica la regla sobre los gastos hechos durante las tratativas en beneficio propio.',
  respaldo=['II.A.3.2']),

 dict(sub='T07.5',
  caso='Tras cinco meses de tratativas para vender su empresa, en las que ambas partes acordaron negociar y el comprador pagó auditorías, el vendedor se retira: el comprador no ofrece más de la mitad del precio pedido y la distancia entre los dos resulta imposible de salvar.',
  enunciado='Según los requisitos exigidos en Chile, ¿responde el vendedor por retirarse?',
  opciones=[
   ('No: retirarse porque los intereses son irreconciliables no es mala fe.',
    'CORRECTO. Para que nazca la responsabilidad precontractual se exige, además del acuerdo en negociar y los gastos, un retiro contrario a la buena fe. Retirarse porque los intereses económicos resultaron irreconciliables es parte de la libertad de negociar.'),
   ('No: solo responde quien se retira después de firmar un contrato.',
    SEMI + 'la responsabilidad precontractual puede nacer antes del contrato. No responde porque su retiro fue de buena fe.'),
   ('Sí: hubo acuerdo en negociar y hubo gastos, y con eso ya basta.',
    'Incorrecto. Falta el tercer requisito: que el retiro sea contrario a la buena fe.'),
   ('Sí: todo retiro de las negociaciones genera responsabilidad.',
    'Incorrecto. El solo retiro no basta: si bastara, nadie negociaría.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno sabe que el retiro de las negociaciones solo genera responsabilidad si es contrario a la buena fe.',
  respaldo=['II.A.3.2']),

 # T07.6 (2)
 dict(sub='T07.6',
  caso='La Municipalidad de Ancud llama a licitación para reparar el techo del gimnasio municipal. La empresa Techos del Sur presenta la propuesta más barata y, antes de que el municipio adjudique, exige que se le considere contratada.',
  enunciado='¿Tiene razón la empresa?',
  opciones=[
   ('No: el contrato se forma recién cuando el municipio adjudica.',
    'CORRECTO. El llamado a licitación es una invitación a ofertar; quienes responden son los oferentes. La adjudicación es el acto por el que el licitante elige la propuesta más ventajosa y la acepta: con ella se forma el contrato.'),
   ('No: los contratos de una municipalidad requieren siempre una ley.',
    SEMI + 'no hace falta una ley; lo que falta es la adjudicación, que es la aceptación del licitante.'),
   ('Sí: el llamado era una oferta, y la empresa la aceptó al responder.',
    'Incorrecto. El llamado no es una oferta, sino una invitación a ofertar: la empresa es la oferente.'),
   ('Sí: la propuesta más barata queda aceptada de pleno derecho.',
    'Incorrecto. El licitante no queda amarrado a ninguna propuesta hasta que adjudica.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno sabe que en la licitación el contrato se forma con la adjudicación.',
  respaldo=['II.A.3.3']),

 # En negativo.
 dict(sub='T07.6',
  caso='Fabricio es mandatario de Zoila. En distintos momentos, Zoila le encarga vender su auto, conseguirle un préstamo de dinero y colocar a interés sus ahorros. Fabricio, que actúa sin consultarle, quiere aprovechar cada encargo para contratar consigo mismo.',
  enunciado='¿En cuál de estos casos NO necesita Fabricio la aprobación de Zoila?',
  opciones=[
   ('Prestarle él mismo el dinero al interés corriente: la ley lo permite.',
    'CORRECTO. El mandatario encargado de tomar dinero prestado puede prestarlo él mismo, al interés designado por el mandante o, a falta de designación, al corriente (art. 2145), sin aprobación.'),
   ('Prestarle él mismo el dinero: el mandatario nunca necesita aprobación.',
    SEMI + 'en otros casos sí la necesita, como para comprar lo que debía vender o tomar prestado el dinero que debía colocar (arts. 2144 y 2145).'),
   ('Comprarse el auto que debía vender: basta que pague el precio de mercado.',
    'Incorrecto. El mandatario no puede comprar lo que se le ordenó vender sin aprobación expresa del mandante (art. 2144), aunque pague un buen precio.'),
   ('Tomar prestados los ahorros que debía colocar: basta que pague interés.',
    'Incorrecto. Facultado para colocar dinero a interés, no puede tomarlo prestado para sí sin aprobación del mandante (art. 2145).')],
  correcta='A', articulos='2144, 2145',
  objetivo='Evaluar si el alumno distingue los casos de autocontratación del mandatario que exigen aprobación del mandante (pregunta en negativo).',
  respaldo=['II.A.3.3']),

 # T13.1 (2)
 dict(sub='T13.1',
  caso='Moisés, de 4 años, recibe en legado de su abuela un fundo en Paine. Un tío sostiene que, como el niño es incapaz, el fundo debe inscribirse a nombre de sus padres.',
  enunciado='¿A nombre de quién debe quedar el fundo?',
  opciones=[
   ('De Moisés: tiene capacidad de goce, aunque no de ejercicio.',
    'CORRECTO. La capacidad de goce, la aptitud para ser titular de derechos, la tiene todo ser humano. Lo que falta a Moisés es la capacidad de ejercicio: no puede administrar ni vender el fundo por sí mismo, y actúan por él sus representantes legales.'),
   ('De Moisés: los menores de edad son plenamente capaces en todo.',
    SEMI + 'Moisés es absolutamente incapaz de ejercicio. Es dueño porque tiene capacidad de goce.'),
   ('De sus padres: un incapaz no puede ser titular de derechos.',
    'Incorrecto. Nadie carece de capacidad de goce; negarla sería negarle la calidad de persona.'),
   ('De sus padres, hasta que Moisés cumpla los dieciocho años.',
    'Incorrecto. Moisés es dueño desde que adquiere el fundo; sus padres solo lo representan.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno distingue la capacidad de goce, que tiene todo ser humano, de la de ejercicio.',
  respaldo=['II.B.2.1']),

 dict(sub='T13.1',
  caso='Abigail tiene 85 años, es ciega y no sabe leer, pero está lúcida y maneja sus asuntos. Quiere comprar un departamento, y el vendedor duda de que pueda contratar por sí misma.',
  enunciado='¿Es Abigail capaz de celebrar la compraventa?',
  opciones=[
   ('Sí: toda persona es capaz, salvo que la ley la declare incapaz.',
    'CORRECTO. La capacidad es la regla general (art. 1446), y la incapacidad solo existe cuando la ley la declara expresamente. Ni la edad, ni la ceguera, ni no saber leer están entre las incapacidades legales.'),
   ('Sí: las personas mayores de dieciocho años son siempre capaces.',
    SEMI + 'un mayor de edad puede ser incapaz, por ejemplo si es demente o disipador interdicto. Abigail es capaz porque ninguna ley la declara incapaz.'),
   ('No: quien no sabe leer no puede obligarse por escrito.',
    'Incorrecto. No saber leer no es una incapacidad legal; la incapacidad solo existe si la ley la declara.'),
   ('No: la ceguera es, en el Código, una causal de incapacidad relativa.',
    'Incorrecto. Los relativamente incapaces son solo los menores adultos y los disipadores interdictos.')],
  correcta='A', articulos='1446',
  objetivo='Evaluar si el alumno aplica la capacidad como regla general y la incapacidad como excepción legal.',
  respaldo=['II.B.2.2', 'II.B.3']),

 # T13.2 (2)
 dict(sub='T13.2',
  caso='Rebeca y Florián son mellizos de 13 años. Cada uno vende su bicicleta, sin intervención de sus padres.',
  enunciado='¿Tienen ambos la misma incapacidad?',
  opciones=[
   ('No: Florián todavía es impúber y Rebeca, en cambio, menor adulta.',
    'CORRECTO. Es impúber el varón que no ha cumplido 14 años y la mujer que no ha cumplido 12 (art. 26). Florián es absolutamente incapaz; Rebeca, menor adulta, es relativamente incapaz (art. 1447).'),
   ('No: la de Rebeca es particular, y la de Florián, absoluta.',
    SEMI + 'Rebeca es menor adulta, y su incapacidad es relativa, no particular.'),
   ('Sí: ambos son impúberes, por ser menores de 14 años.',
    'Incorrecto. La mujer deja de ser impúber a los 12 años.'),
   ('Sí: ambos son menores adultos, por ser mayores de 12 años.',
    'Incorrecto. El varón sigue siendo impúber hasta los 14 años.')],
  correcta='A', articulos='26, 1447',
  objetivo='Evaluar si el alumno aplica la distinta edad de la pubertad según el sexo y la incapacidad que corresponde.',
  respaldo=['II.B.3.1', 'II.B.3.2']),

 dict(sub='T13.2',
  caso='Un niño de 11 años compra a crédito un celular en una tienda, y su tío Eliseo firma como fiador de esa deuda (la fianza es la garantía por la que un tercero se obliga a pagar si el deudor no lo hace). El niño no paga.',
  enunciado='¿Puede la tienda cobrarle al tío?',
  opciones=[
   ('No: los actos del absolutamente incapaz nunca admiten caución.',
    'CORRECTO. Los actos de los absolutamente incapaces no producen ni aun obligaciones naturales, y no admiten caución (art. 1447 inc. 2°). La fianza no puede garantizar esa deuda.'),
   ('No: la fianza solo puede garantizar deudas de comerciantes.',
    SEMI + 'la fianza no se limita a los comerciantes. No vale porque los actos del absolutamente incapaz no admiten caución.'),
   ('Sí: la fianza existe precisamente para garantizar al incapaz.',
    'Incorrecto. La ley dice lo contrario: los actos de los absolutamente incapaces no admiten caución.'),
   ('Sí: el acto genera una obligación natural, que la fianza garantiza.',
    'Incorrecto. Los actos de los absolutamente incapaces no producen ni aun obligaciones naturales.')],
  correcta='A', articulos='1447',
  objetivo='Evaluar si el alumno sabe que los actos de los absolutamente incapaces no producen obligaciones naturales ni admiten caución.',
  respaldo=['II.B.3', 'II.B.3.1']),

 # T13.3 (2)
 dict(sub='T13.3',
  caso='Yolanda tiene 17 años y trabaja como diseñadora. Con lo que gana compró un estacionamiento, y ahora quiere hipotecarlo para pedir un crédito.',
  enunciado='¿Puede hacerlo por sí sola?',
  opciones=[
   ('No: necesita autorización del juez con conocimiento de causa.',
    'CORRECTO. Respecto de su peculio profesional, el menor adulto es mirado como mayor de edad, pero sus bienes raíces, aunque pertenezcan al peculio, no se pueden enajenar ni gravar sin autorización del juez con conocimiento de causa (art. 254).'),
   ('No: todo acto de un menor adulto requiere el permiso de sus padres.',
    SEMI + 'respecto de su peculio se la mira como mayor de edad. Lo que necesita es la autorización del juez, por tratarse de un bien raíz.'),
   ('Sí: respecto de su peculio se la mira como mayor, sin límite.',
    'Incorrecto. Hay un límite: los bienes raíces del peculio no se gravan sin autorización judicial.'),
   ('Sí: basta que lo autorice cualquiera de sus padres por escrito.',
    'Incorrecto. Para gravar el bien raíz del peculio, la autorización debe darla el juez con conocimiento de causa.')],
  correcta='A', articulos='254',
  objetivo='Evaluar si el alumno aplica el límite del peculio profesional respecto de los bienes raíces.',
  respaldo=['II.B.3.2']),

 dict(sub='T13.3',
  caso='Edmundo, de 16 años, le pide prestados $100.000 a su tía, sin autorización de sus padres. Ya mayor de edad, le paga voluntariamente. Un mes después le exige que se los devuelva, porque el préstamo era nulo.',
  enunciado='¿Debe la tía devolver el dinero?',
  opciones=[
   ('No: era una obligación natural, y lo pagado se retiene.',
    'CORRECTO. Los actos de los relativamente incapaces, como el menor adulto, generan obligaciones naturales (art. 1470 Nº 1): no dan derecho a exigir su cumplimiento, pero una vez cumplidas autorizan a retener lo que se pagó.'),
   ('No: todo pago hecho por un mayor de edad es irrevocable.',
    SEMI + 'un pago puede repetirse en muchos casos. Aquí se retiene porque pagó una obligación natural.'),
   ('Sí: el préstamo era nulo y no producía ningún efecto jurídico.',
    'Incorrecto. A diferencia de los del impúber, los actos del menor adulto sí generan obligaciones naturales.'),
   ('Sí: el menor adulto no puede contraer ninguna obligación.',
    'Incorrecto. Puede obligarse con autorización o en su peculio, y sin ellas genera una obligación natural.')],
  correcta='A', articulos='1470 Nº 1',
  objetivo='Evaluar si el alumno sabe que el acto del menor adulto genera una obligación natural que permite retener lo pagado.',
  respaldo=['II.B.3.2']),

 # T13.4 (2). En negativo.
 dict(sub='T13.4',
  caso='Clemente y Lidia, casados en sociedad conyugal y no separados, firman una compraventa por la que él le vende a ella su piano. Lidia, además, le vende a su hijo de 14 años, sujeto a su patria potestad, una colección de monedas. Y Clemente, sin autorización de Lidia, le arrienda a una cadena de farmacias por nueve años un local comercial urbano que es un bien propio de ella.',
  enunciado='¿Cuál de estos actos NO adolece de nulidad absoluta?',
  opciones=[
   ('El arriendo del local: vale, pero solo rige por cinco años.',
    'CORRECTO. Sin autorización de la mujer, el marido no puede arrendar los predios urbanos de ella por más de cinco años. El contrato no es nulo: rige solo por ese tiempo, y el exceso es inoponible a la mujer (arts. 1749, 1756 y 1757).'),
   ('El arriendo del local: adolece solo de nulidad relativa.',
    SEMI + 'el arriendo no es nulo de ninguna clase: rige por cinco años y el exceso es inoponible a la mujer.'),
   ('La venta entre cónyuges: su nulidad es relativa, porque protege a Lidia.',
    'Incorrecto. La compraventa entre cónyuges no separados judicialmente está prohibida del todo (art. 1796): su sanción es la nulidad absoluta.'),
   ('La venta de Lidia a su hijo: solo es inoponible al hijo.',
    'Incorrecto. La compraventa entre el padre o la madre y el hijo sujeto a patria potestad está prohibida del todo: nulidad absoluta.')],
  correcta='A', articulos='1749, 1756, 1757, 1796',
  objetivo='Evaluar si el alumno distingue las sanciones de las incapacidades particulares (pregunta en negativo).',
  respaldo=['II.B.3.3']),

 dict(sub='T13.4',
  caso='Nadia es curadora de su sobrino Teófilo, que tiene una enfermedad mental. Sin pedir autorización a nadie, le vende al hermano de ella el auto de Teófilo. No hay otros curadores.',
  enunciado='¿Qué sanción tiene la venta?',
  opciones=[
   ('Nulidad relativa: faltó la autorización del juez, por el interés del hermano.',
    'CORRECTO. Los actos en que tengan interés el tutor o curador o sus hermanos solo pueden celebrarse con autorización de los otros guardadores no implicados o del juez en subsidio (art. 412 inc. 1°). La incapacidad no prohíbe del todo el acto, sino que exige la autorización de otro: nulidad relativa.'),
   ('Nulidad relativa: los actos de un pupilo son siempre rescindibles.',
    SEMI + 'la nulidad viene de la incapacidad particular de la curadora, que debía obtener la autorización del juez.'),
   ('Nulidad absoluta: la ley prohíbe del todo que el hermano compre.',
    'Incorrecto. La prohibición total del art. 412 inc. 2° es para comprar o arrendar bienes raíces del pupilo. Un auto puede venderse con autorización.'),
   ('Ninguna: la limitación alcanza al curador, y no a sus parientes.',
    'Incorrecto. El art. 412 inc. 1° alcanza también los actos en que tengan interés los hermanos del guardador.')],
  correcta='A', articulos='412',
  objetivo='Evaluar si el alumno aplica la nulidad relativa a la incapacidad particular que exige la autorización de otro.',
  respaldo=['II.B.3.3', 'II.A.3.3']),

 # T17.1 (1)
 dict(sub='T17.1',
  caso='En una semana, una notaría de Talca ve cuatro trámites: la escritura pública de venta de una casa; la autorización judicial para hipotecar un departamento de un niño; el contrato escrito de compraventa de una máquina de $5.000.000, y la notificación al deudor de la cesión de un crédito.',
  enunciado='¿Cuál de esas formalidades tiene por fin proteger a los terceros?',
  opciones=[
   ('La notificación de la cesión: es una medida de publicidad sustancial.',
    'CORRECTO. Las medidas de publicidad miran hacia afuera del acto y protegen a los terceros; la notificación de la cesión es una de publicidad sustancial. La escritura es una solemnidad, la autorización es habilitante y el escrito de la máquina es una formalidad de prueba.'),
   ('La notificación de la cesión: es una solemnidad de ese contrato.',
    SEMI + 'su omisión no afecta la existencia ni la validez de la cesión: la hace inoponible. Es una medida de publicidad.'),
   ('La autorización judicial: protege a quienes contratan con el niño.',
    'Incorrecto. La formalidad habilitante protege al incapaz, no a los terceros.'),
   ('El contrato escrito: su fin es que los terceros conozcan el negocio.',
    'Incorrecto. Es una formalidad de prueba: sirve para acreditar el acto entre las partes.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno clasifica formalidades según su fin.',
  respaldo=['II.E.2']),

 # T17.2 (2)
 dict(sub='T17.2',
  caso='Graciela le dona a su sobrino $10.000.000 por escrito, sin pedir la autorización del juez competente que la ley exige para las donaciones entre vivos (la insinuación).',
  enunciado='¿Qué valor tiene la donación?',
  opciones=[
   ('Vale hasta dos centavos y es nula en el resto: faltó la insinuación.',
    'CORRECTO. La insinuación es una solemnidad de validez: la donación no insinuada solo vale hasta el valor de dos centavos y es nula en el exceso (art. 1401), de nulidad absoluta (art. 1682).'),
   ('Vale hasta dos centavos y es nula en el exceso: hubo lesión enorme.',
    SEMI + 'no hay lesión enorme en una donación; la sanción viene de omitir la insinuación.'),
   ('Es inexistente: la insinuación es una solemnidad de su existencia.',
    'Incorrecto. La insinuación condiciona la validez, no la existencia: la donación existe.'),
   ('Vale íntegra: la donación es consensual y no requiere formalidad alguna.',
    'Incorrecto. La donación entre vivos requiere insinuación, y sin ella es nula en el exceso de dos centavos.')],
  correcta='A', articulos='1401, 1682',
  objetivo='Evaluar si el alumno aplica la insinuación como solemnidad de validez y su sanción.',
  respaldo=['II.E.2.1']),

 dict(sub='T17.2',
  caso='Ramiro le vende a Ximena una colección de grabados antiguos en $60.000.000 por documento privado firmado por ambos. Después, Ramiro sostiene que la venta es nula: una venta tan cuantiosa debía hacerse por escritura pública, como la de una casa.',
  enunciado='¿Qué valor tiene la venta de la colección?',
  opciones=[
   ('Vale: las solemnidades legales no se extienden por analogía a otros actos.',
    'CORRECTO. Las solemnidades legales son de derecho estricto y se interpretan restrictivamente: no se extienden a actos parecidos ni se exigen otras que las que la ley señala. La escritura pública se exige para la venta de bienes raíces, servidumbres, censos y sucesiones (art. 1801 inc. 2°).'),
   ('Vale: un documento privado equivale siempre a una escritura pública.',
    SEMI + 'no son equivalentes; cuando la ley exige escritura pública, el documento privado no basta. Aquí vale porque la ley no la exige.'),
   ('Es nula: por su valor, rige la misma solemnidad de los inmuebles.',
    'Incorrecto. El valor no hace solemne un acto: solo lo son los que la ley declara tales.'),
   ('Es inexistente: le faltó la escritura pública que exige toda venta cuantiosa.',
    'Incorrecto. No existe esa regla: rige el consensualismo, y los actos solemnes son la excepción.')],
  correcta='A', articulos='1801 inc. 2°',
  objetivo='Evaluar si el alumno aplica el carácter de derecho estricto de las solemnidades.',
  respaldo=['II.E.2.1']),

 # T17.3 (2)
 dict(sub='T17.3',
  caso='El curador de Remigio, de 16 años, le confía la administración de un pequeño almacén que forma parte de los bienes de Remigio. Remigio quiere comprar mercadería para el almacén.',
  enunciado='¿Qué formalidad habilitante exige la ley para esa compra?',
  opciones=[
   ('Una autorización: el curador le da permiso antes de comprar.',
    'CORRECTO. El curador que confía al pupilo la administración de una parte de sus bienes debe autorizar los actos que este ejecute en ella (art. 440 inc. 2°). La autorización es un permiso previo.'),
   ('Una autorización: el juez debe aprobar después cada compra.',
    SEMI + 'la autorización es previa y aquí la da el curador. La aprobación judicial posterior de un acto es la homologación.'),
   ('Una homologación: el curador aprueba después lo que Remigio hizo.',
    'Incorrecto. La homologación es la aprobación judicial posterior; aquí se exige un permiso previo del curador.'),
   ('Ninguna: al confiarle el almacén, Remigio pasa a ser capaz.',
    'Incorrecto. Remigio sigue siendo incapaz; para los actos en esa parte de sus bienes necesita la autorización del curador.')],
  correcta='A', articulos='440 inc. 2°',
  objetivo='Evaluar si el alumno identifica la autorización como formalidad habilitante y la distingue de la homologación.',
  respaldo=['II.E.2.2']),

 dict(sub='T17.3',
  caso='Tres hermanos parten la herencia de su padre por medio de un partidor (quien hace la división de la herencia). Uno de ellos está bajo curaduría. Dictado el laudo, la sentencia final del partidor, los otros dos piden al conservador inscribir sus adjudicaciones.',
  enunciado='¿Produce ya sus efectos la partición?',
  opciones=[
   ('Aún no: falta que el juez apruebe el laudo y que quede ejecutoriado.',
    'CORRECTO. La partición en que tienen interés personas bajo tutela o curaduría debe someterse a la aprobación del juez (art. 1342), una homologación. Mientras el laudo no quede confirmado por resolución ejecutoriada, la partición no está firme ni produce efectos.'),
   ('Aún no: toda partición requiere la firma de un notario público.',
    SEMI + 'no es el notario lo que falta, sino la homologación del laudo por el juez.'),
   ('Sí: el laudo del partidor produce efectos desde que se dicta.',
    'Incorrecto. Cuando hay un interesado bajo curaduría, el laudo necesita la aprobación judicial.'),
   ('Sí: la aprobación del juez solo se exige si hay interesados ausentes.',
    'Incorrecto. También se exige cuando tienen interés personas bajo tutela o curaduría (art. 1342).')],
  correcta='A', articulos='1342',
  objetivo='Evaluar si el alumno aplica la homologación de la partición y su efecto.',
  respaldo=['II.E.2.2']),

 # T17.4 (2)
 dict(sub='T17.4',
  caso='Pamela y Alfonso firman un contrato escrito de compraventa de un caballo en $4.000.000. Pamela quiere probar con testigos que, al firmarlo, acordaron además de palabra un pago adicional de $80.000 por el transporte, suma que no alcanza a dos unidades tributarias.',
  enunciado='¿Puede Pamela probar ese pago adicional con testigos?',
  opciones=[
   ('No: no se admiten testigos para agregar a lo escrito, aunque sea poco.',
    'CORRECTO. No es admisible la prueba de testigos en cuanto adicione o altere lo que se expresa en el contrato, ni sobre lo que se alegue dicho antes, al tiempo o después de su otorgamiento, aun cuando se trate de una cosa cuyo valor no alcance a dos unidades tributarias (art. 1709 inc. 2°).'),
   ('No: los pactos verbales que acompañan a un contrato escrito son nulos.',
    SEMI + 'el pacto verbal no es nulo; lo que pierde es la prueba de testigos (formalidad de prueba).'),
   ('Sí: como la suma no alcanza a dos unidades tributarias, se admiten testigos.',
    'Incorrecto. La regla del art. 1709 inc. 2° rige aunque la adición sea de menor valor.'),
   ('Sí: el pacto es consensual, así que se prueba por cualquier medio.',
    'Incorrecto. Que el acto sea consensual no evita las limitaciones a la prueba de testigos.')],
  correcta='A', articulos='1709',
  objetivo='Evaluar si el alumno aplica la inadmisibilidad de testigos para adicionar lo escrito.',
  respaldo=['II.E.2.3']),

 dict(sub='T17.4',
  caso='Gustavo le cede a Anselma un crédito de $2.500.000 que tiene contra Matilde. Nadie le comunica la cesión a Matilde, que tampoco la acepta. Al vencimiento, Matilde le paga a Gustavo, y Anselma le exige a Matilde que le pague a ella.',
  enunciado='¿Puede Anselma cobrarle a Matilde?',
  opciones=[
   ('No: sin notificación ni aceptación, la cesión no afecta a Matilde.',
    'CORRECTO. La notificación al deudor es una medida de publicidad sustancial: mientras no se notifique o el deudor la acepte, la cesión no produce efecto contra él (art. 1902). Le es inoponible, aunque no es nula.'),
   ('No: la cesión de créditos es nula si no se hace por escritura pública.',
    SEMI + 'la cesión no es nula; lo que falta es la notificación, y su omisión la hace inoponible al deudor.'),
   ('Sí: la cesión es válida entre las partes y produce efecto contra todos.',
    'Incorrecto. Sin notificación ni aceptación no produce efecto contra el deudor ni contra terceros.'),
   ('Sí: Matilde pagó mal, y la sanción es la nulidad de ese pago suyo.',
    'Incorrecto. Para Matilde, su acreedor seguía siendo Gustavo; la falta de notificación hace la cesión inoponible.')],
  correcta='A', articulos='1902',
  objetivo='Evaluar si el alumno aplica la inoponibilidad por omisión de una medida de publicidad sustancial.',
  respaldo=['II.E.2.4']),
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

POSICION = 'CADBBDACADCBDABCBADCABDCADBCBAD'
assert len(POSICION) == len(ITEMS)
for _it, _destino in zip(ITEMS, POSICION):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _ops.insert('ABCD'.index(_destino), _ok)
    _it['opciones'], _it['correcta'] = _ops, _destino

INFORME = dict(
 titulo='Discriminación MC · Tanda 9: Voluntad, formación del consentimiento, capacidad y formalidades',
 puntos=[
  ('Conceptos generales y seriedad de la voluntad (II.A.1-2.1)', 'Voluntad expresada en broma.'),
  ('Manifestación expresa y tácita (II.A.2.2)', 'Solidaridad expresa (en negativo); conducta equívoca.'),
  ('El silencio (II.A.2.2)', 'Providencias urgentes del profesional que se excusa; silencio como repudio.'),
  ('Voluntad en los unilaterales y consentimiento (II.A.3.1-3.2)', 'Desahucio recepticio no enviado.'),
  ('La oferta (II.A.3.2)', 'Condición implícita del art. 105 inc. 2°; retractación tempestiva.'),
  ('La aceptación (II.A.3.2)', 'Vuelta de correo; aceptación parcial de oferta divisible.'),
  ('Momento y lugar (II.A.3.2)', 'Incapacidad posterior a la aceptación; residencia del aceptante.'),
  ('Negociaciones preliminares (II.A.3.2)', 'Gasto en beneficio propio; retiro de buena fe.'),
  ('Casos especiales (II.A.3.3)', 'Adjudicación; autocontrato del mandatario (en negativo).'),
  ('Concepto y clases de capacidad (II.B.1-2)', 'Capacidad de goce del niño; la capacidad como regla.'),
  ('Incapacidad absoluta (II.B.3.1)', 'Pubertad según el sexo; actos que no admiten caución.'),
  ('Incapacidad relativa (II.B.3.2)', 'Bien raíz del peculio; obligación natural.'),
  ('Incapacidades particulares (II.B.3.3)', 'Sanciones (en negativo); curadora y hermano.'),
  ('Concepto y clases de formalidades (II.E.1-2)', 'Clasificar por el fin.'),
  ('Solemnidades (II.E.2.1)', 'Insinuación; derecho estricto.'),
  ('Formalidades habilitantes (II.E.2.2)', 'Autorización del curador; homologación de la partición.'),
  ('Prueba y publicidad (II.E.2.3-2.4)', 'Testigos contra lo escrito; cesión no notificada.'),
 ],
 cobertura=[],
 revisar=[],
 avisos=[],
 redundancia='',
)
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]

# Datos del informe (comunes a la tanda 9, en informe_tanda9.py)
from informe_tanda9 import AVISOS as _AV, REDUNDANCIA as _RE, REVISAR as _RV  # noqa: E402
INFORME['avisos'] = _AV
INFORME['redundancia'] = _RE
INFORME['revisar'] = _RV['lote_mc10']
