# Evaluación de Acto Jurídico, tanda 6: Dolo (tema 10), Fuerza (tema 11) y Lesión (tema 23). Discriminación MC.
# Mismos criterios que lote_mc6.py: el caso da hechos y no calificaciones; distractores que son errores
# jurídicos reales; en cada pregunta una opción llega a la conclusión correcta por una razón
# equivocada; todas las opciones con el mismo formato "Conclusión: razón"; paridad de extensión; las
# palabras absolutas repartidas entre correctas e incorrectas. Ninguna pregunta en negativo hasta que
# Laura diga si le gusta aj-mc-110. Puntos discutidos (sanción de la fuerza física, simple mentira)
# presentados como tales.
# La posición de la correcta se reparte al final con POSICION: las opciones se redactan con la
# correcta primero y POSICION la mueve a su letra, sin alterar el orden de las demás.
#
# Formato de cada ítem: el mismo de lote_mc1.py.
TABLA = 'Discriminación MC'
PREFIJO = 'aj-mc'

SEMI = 'Incorrecto. Llega a la conclusión correcta por una razón equivocada: '

ITEMS = [
 # T10.1 Concepto de dolo, sus ámbitos y elementos (7 exámenes: 2)
 dict(sub='T10.1',
  caso='Teresa vende a Iván un terreno en Pirque. Le dice que mide 1.000 metros cuadrados, sabiendo que mide 800. En la misma reunión le entrega el plano y la inscripción, que dicen 800 en la primera página. Iván no los lee y compra.',
  enunciado='¿Hay dolo que vicie el consentimiento de Iván?',
  opciones=[
   ('En principio no: la simple mentira no basta si la víctima no puso una vigilancia mediana.',
    'CORRECTO. Una doctrina casi uniforme sostiene que la simple mentira, por regla general, no es dolo: debe ir acompañada de intención de dañar, de verosimilitud y de que la víctima haya puesto al menos una vigilancia mediana. Iván tenía la superficie real en sus manos y no la leyó.'),
   ('No: el dolo exige maniobras elaboradas, y una mentira no puede serlo.',
    SEMI + 'el elemento material del dolo puede consistir en maniobras, en una mentira o en la reticencia. Lo que falla aquí son las circunstancias que deben acompañar a la mentira, en especial la vigilancia mediana de la víctima.'),
   ('Sí: toda afirmación falsa hecha a sabiendas para convencer a otro es dolo.',
    'Incorrecto. Por regla general la simple mentira no basta: debe ir acompañada de intención de dañar, verosimilitud y una vigilancia mediana de la víctima, que aquí faltó.'),
   ('Sí: basta que Iván se haya representado la superficie en forma equivocada.',
    'Incorrecto. La falsa representación es común al error y al dolo; lo propio del dolo es un engaño que reúna sus elementos, y por regla general la sola mentira no basta.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que, por regla general, la simple mentira no basta para el dolo.',
  respaldo=['II.A.6.1']),

 dict(sub='T10.1',
  caso='Una constructora firma sin problemas un contrato para levantar un galpón. Durante la obra, para ahorrar, usa a escondidas planchas de techo más delgadas que las pactadas, y el techo se vuela con el primer temporal. El dueño sufre pérdidas que nadie previó al contratar.',
  enunciado='¿Qué efecto tiene la conducta de la constructora?',
  opciones=[
   ('Agrava su responsabilidad: responde de todos los perjuicios directos (art. 1558).',
    'CORRECTO. El dolo en el cumplimiento no es un vicio del consentimiento, porque el contrato se celebró sin vicios. Agrava la responsabilidad del deudor, que responde no solo de los perjuicios previstos, sino de todos los que fueron consecuencia inmediata o directa del incumplimiento (art. 1558).'),
   ('Agrava su responsabilidad: además deja el contrato nulo desde su celebración.',
    SEMI + 'el contrato se celebró sin vicios y sigue siendo válido. El dolo en el cumplimiento solo agrava la responsabilidad (art. 1558).'),
   ('Permite anular el contrato: el dolo es siempre un vicio del consentimiento.',
    'Incorrecto. El dolo aparece en tres ámbitos. Solo en la celebración del acto es un vicio del consentimiento; en el cumplimiento agrava la responsabilidad del deudor.'),
   ('Ninguno especial: responde solo de los perjuicios que se previeron al contratar.',
    'Incorrecto. Esa es la regla del deudor que no actuó con dolo. El que actuó con dolo responde también de los perjuicios imprevistos que sean consecuencia directa del incumplimiento (art. 1558).')],
  correcta='A',
  articulos='1558',
  objetivo='Evaluar si el alumno sabe que el dolo en el cumplimiento agrava la responsabilidad del deudor y no anula el contrato.',
  respaldo=['II.A.6.1']),

 # T10.2 Clases de dolo (5 exámenes: 2)
 dict(sub='T10.2',
  caso='Rubén vende su casa en Curacaví sabiendo que la fosa séptica rebalsa todos los inviernos. Alejandra visita la casa en verano, no pregunta por la fosa y Rubén no le dice nada. Si lo hubiera sabido, no habría comprado.',
  enunciado='¿Está viciado el consentimiento de Alejandra?',
  opciones=[
   ('Sí: callar lo que debía informar es dolo negativo, y aquí fue determinante.',
    'CORRECTO. La reticencia, guardar silencio sobre circunstancias que se tenía la obligación de dar a conocer, es la forma más importante de dolo negativo, que se rige por los mismos principios que el positivo. Fue determinante y viene de la otra parte.'),
   ('Sí: cualquier silencio del vendedor sobre la cosa vicia la compraventa.',
    SEMI + 'no todo silencio es dolo: lo es el que recae sobre circunstancias que se tenía la obligación de dar a conocer, y que lleva a la otra parte a contratar.'),
   ('No: solo un engaño activo, como adulterar algo, puede constituir dolo.',
    'Incorrecto. Además del dolo positivo existe el negativo, que consiste en ocultar hechos verdaderos y se rige por los mismos principios.'),
   ('No: Alejandra debió preguntar, y quien calla lo que no le preguntan no engaña.',
    'Incorrecto. El deber de informar no depende de que la otra parte pregunte: el silencio sobre lo que se debía dar a conocer es reticencia.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno reconoce la reticencia como dolo negativo capaz de viciar el consentimiento.',
  respaldo=['II.A.6.2']),

 dict(sub='T10.2',
  caso='Nicolás ya había decidido comprar el kayak de Paula. Ella le dice que tiene un año de uso (tiene cinco), y por eso le cobra $150.000 más. Nicolás habría comprado igual, pero más barato.',
  enunciado='¿Qué puede pedir Nicolás?',
  opciones=[
   ('Solo perjuicios: el engaño no lo llevó a comprar y el contrato es válido.',
    'CORRECTO. El dolo fue incidental: no decidió la celebración, solo sus condiciones. El dolo incidental no vicia el consentimiento; Nicolás puede demandar los perjuicios, lo que pagó de más (art. 1458 inc. 2°).'),
   ('Solo perjuicios: el engaño de una de las partes nunca anula una compraventa.',
    SEMI + 'el dolo de una de las partes sí anula el contrato cuando además es principal. Aquí no lo anula porque fue incidental.'),
   ('La nulidad relativa: basta que el engaño venga de la otra parte del contrato.',
    'Incorrecto. En los contratos el dolo debe ser obra de una de las partes y además principal. El de Paula fue incidental.'),
   ('La nulidad absoluta: el engaño sobre los años de uso hace ilícito el objeto.',
    'Incorrecto. El dolo no produce nulidad absoluta; cuando vicia, la sanción es la nulidad relativa. Y aquí no vicia, porque fue incidental.')],
  correcta='A',
  articulos='1458',
  objetivo='Evaluar si el alumno distingue el dolo incidental y su consecuencia: el contrato es válido y solo da acción de perjuicios.',
  respaldo=['II.A.6.2', 'II.A.6.6']),

 # T10.3 Cuándo el dolo vicia el consentimiento (10 exámenes: 4)
 dict(sub='T10.3',
  caso='Gustavo compra a Marisol un departamento porque el conserje del edificio, por su cuenta y sin que Marisol lo sepa, le inventa que el edificio tendrá piscina temperada el próximo año. Sin eso, Gustavo no habría comprado.',
  enunciado='¿Puede Gustavo pedir la nulidad de la compraventa?',
  opciones=[
   ('No: en un contrato el dolo siempre debe ser obra de una de las partes.',
    'CORRECTO. En los actos bilaterales el dolo vicia solo si es principal y obra de una de las partes (art. 1458). El del conserje fue determinante, pero es de un tercero: el contrato es válido y Gustavo solo tiene acción de perjuicios.'),
   ('No: el dolo solo vicia cuando es incidental y lo comete la otra parte.',
    SEMI + 'el dolo que vicia es el principal, no el incidental. Aquí no vicia porque lo cometió un tercero.'),
   ('Sí: basta que el engaño haya sido determinante, venga de quien venga.',
    'Incorrecto. Esa es la regla de los actos unilaterales. En los bilaterales el dolo además debe ser obra de una de las partes.'),
   ('Sí: Marisol se benefició con la venta, y eso la hace partícipe del engaño.',
    'Incorrecto. Quien solo se aprovechó del dolo no se vuelve su autor: responde de perjuicios hasta el monto del provecho, pero el contrato no se anula.')],
  correcta='A',
  articulos='1458',
  objetivo='Evaluar si el alumno sabe que el dolo de un tercero, aunque determinante, no vicia un contrato bilateral.',
  respaldo=['II.A.6.3']),

 dict(sub='T10.3',
  caso='Muere el padre de Ximena. Un acreedor del difunto le muestra a Ximena balances adulterados para hacerle creer que la herencia no tiene deudas, y ella la acepta. Sin ese engaño, no la habría aceptado.',
  enunciado='¿Puede Ximena rescindir su aceptación?',
  opciones=[
   ('Sí: en todo acto unilateral basta que el dolo sea principal.',
    'CORRECTO. La aceptación de una herencia es un acto unilateral y puede rescindirse si se obtuvo por dolo (art. 1234). En estos actos basta que el dolo sea principal, y da igual que venga de un tercero.'),
   ('Sí: el engaño vicia todo acto, sea principal o incidental.',
    SEMI + 'el dolo incidental no vicia ningún acto. Aquí vicia porque fue principal, y en los actos unilaterales eso basta.'),
   ('No: el engaño debe ser obra de una de las partes del acto.',
    'Incorrecto. Ese requisito es de los actos bilaterales. En los unilaterales hay una sola parte, y da igual quién cometió el engaño.'),
   ('No: la aceptación de una herencia es irrevocable y no admite vicios.',
    'Incorrecto. El art. 1234 permite rescindir la aceptación obtenida por fuerza o dolo.')],
  correcta='A',
  articulos='1234',
  objetivo='Evaluar si el alumno aplica la regla del dolo en los actos unilaterales a una aceptación de herencia obtenida por el engaño de un tercero.',
  respaldo=['II.A.6.3']),

 dict(sub='T10.3',
  caso='Al terminar su matrimonio, Carmen renuncia a los gananciales (su parte en lo que la sociedad conyugal ganó durante el matrimonio) porque su exmarido, que administraba los bienes, le ocultó con documentos falsos dos departamentos. Sin eso, no habría renunciado.',
  enunciado='¿Puede Carmen dejar sin efecto su renuncia?',
  opciones=[
   ('Sí: el art. 1782 permite rescindirla si se obtuvo por engaño.',
    'CORRECTO. La renuncia a los gananciales puede rescindirse si la mujer o sus herederos fueron inducidos a ella por engaño (art. 1782 inc. 2°). Es un acto unilateral, y basta que el dolo sea principal.'),
   ('Sí: esa renuncia puede revocarse libremente en cualquier momento.',
    SEMI + 'la renuncia no se revoca a voluntad. Carmen puede pedir su rescisión porque se obtuvo por un engaño determinante (art. 1782).'),
   ('No: es un acto unilateral, y en esos actos el engaño no importa.',
    'Incorrecto. El dolo también importa en los actos unilaterales; el art. 1782 es justamente una de las normas que lo muestran.'),
   ('No: solo puede cobrarle perjuicios al exmarido por el engaño.',
    'Incorrecto. El engaño fue determinante, y la ley permite rescindir la renuncia (art. 1782), no solo cobrar perjuicios.')],
  correcta='A',
  articulos='1782',
  objetivo='Evaluar si el alumno sabe que la renuncia a los gananciales obtenida por engaño puede rescindirse (art. 1782).',
  respaldo=['II.A.6.3']),

 dict(sub='T10.3',
  caso='Andrés le vendió su auto a Josefa diciéndole que nunca había chocado, lo que era falso. En el juicio se prueba que Josefa también buscaba ese modelo por su color y su precio, y el juez concluye que no está claro que, sin la mentira, no lo habría comprado.',
  enunciado='¿Vicia el consentimiento de Josefa la mentira de Andrés?',
  opciones=[
   ('No: debe aparecer claramente que sin el dolo no se habría contratado.',
    'CORRECTO. El art. 1458 exige que el dolo sea obra de una de las partes y que aparezca claramente que sin él no se hubiera contratado. Si eso no está claro, el dolo no se tiene por principal y no vicia.'),
   ('No: el engaño de la otra parte solo da derecho a pedir perjuicios.',
    SEMI + 'el dolo de la otra parte sí vicia el consentimiento cuando es principal. Aquí no vicia porque no aparece claramente que fuera determinante.'),
   ('Sí: basta que la mentira haya podido influir en la decisión de comprar.',
    'Incorrecto. No basta una influencia posible: el art. 1458 exige que aparezca claramente que sin el dolo no se habría contratado.'),
   ('Sí: todo engaño de la otra parte se presume determinante.',
    'Incorrecto. El dolo no se presume (art. 1459), y menos su carácter determinante: quien lo alega debe probar que fue principal.')],
  correcta='A',
  articulos='1458, 1459',
  objetivo='Evaluar si el alumno sabe que el art. 1458 exige que aparezca claramente que sin el dolo no se habría contratado.',
  respaldo=['II.A.6.3', 'II.A.6.4']),

 # T10.4 Prueba del dolo (0 exámenes: 2)
 dict(sub='T10.4',
  caso='Rodrigo demanda la nulidad de la compra de un velero porque dice que el vendedor le escondió una filtración en el casco. El vendedor sostiene que no tiene nada que demostrar.',
  enunciado='¿Quién debe probar el engaño?',
  opciones=[
   ('Rodrigo: el dolo no se presume y debe probarlo quien lo alega.',
    'CORRECTO. El dolo no se presume sino en los casos especialmente previstos por la ley; en los demás debe probarse (art. 1459), porque la ley presume la buena fe (art. 707).'),
   ('Rodrigo: el dolo solo puede probarse con documentos firmados por el vendedor.',
    SEMI + 'el dolo puede probarse por cualquier medio, sin las limitaciones a la prueba de testigos de los arts. 1708 y 1709.'),
   ('El vendedor: debe demostrar que actuó de buena fe al vender.',
    'Incorrecto. La buena fe se presume (art. 707): no es el vendedor quien debe probarla, sino Rodrigo quien debe probar el dolo.'),
   ('El vendedor: el dolo se presume cuando una parte sale perjudicada.',
    'Incorrecto. El dolo no se presume sino en los casos especialmente previstos por la ley (art. 1459), y el perjuicio no es uno de ellos.')],
  correcta='A',
  articulos='707, 1459, 1708, 1709',
  objetivo='Evaluar si el alumno sabe que el dolo no se presume y debe probarlo quien lo alega.',
  respaldo=['II.A.6.4']),

 dict(sub='T10.4',
  caso='Muerto don Julio, su sobrino Matías guarda el testamento en una caja fuerte durante un año, sin mostrárselo a nadie. Los demás herederos piden que se lo declare indigno de sucederlo.',
  enunciado='¿Deben los herederos probar la intención de Matías?',
  opciones=[
   ('No: la ley presume el dolo por el mero hecho de ocultar el testamento.',
    'CORRECTO. Es indigno quien dolosamente detuvo u ocultó el testamento del difunto, presumiéndose dolo por el mero hecho de la detención u ocultación (art. 968 Nº 5).'),
   ('No: en materia de sucesiones el dolo se presume siempre.',
    SEMI + 'no hay una presunción general en las sucesiones. La ley presume el dolo en este caso concreto (art. 968 Nº 5).'),
   ('Sí: el dolo nunca se presume y debe probarse en todo caso.',
    'Incorrecto. El art. 1459 exceptúa los casos especialmente previstos por la ley, y este es uno de ellos (art. 968 Nº 5).'),
   ('Sí: la buena fe se presume, y esa presunción no admite excepciones.',
    'Incorrecto. La presunción de buena fe cede en los casos en que la ley establece la contraria, como el art. 968 Nº 5.')],
  correcta='A',
  articulos='968, 1459',
  objetivo='Evaluar si el alumno reconoce la presunción de dolo del art. 968 Nº 5.',
  respaldo=['II.A.6.4']),

 # T10.5 Condonación o renuncia del dolo (0 exámenes: 1)
 dict(sub='T10.5',
  caso='Al comprar una bodega, Alonso firma una escritura con esta cláusula: "El comprador renuncia a reclamar por cualquier engaño del vendedor en esta venta". El vendedor le había ocultado, con documentos falsos, que la bodega se inunda, y Alonso lo descubre un año después.',
  enunciado='¿Le impide la cláusula a Alonso reclamar por el engaño?',
  opciones=[
   ('No: el dolo solo puede perdonarse cuando la víctima ya lo conoce.',
    'CORRECTO. El dolo solo puede perdonarse después de cometido y una vez conocido por la víctima. Al firmar, Alonso no sabía del engaño, y la renuncia anticipada al dolo no vale (art. 1465).'),
   ('No: el dolo no puede perdonarse nunca, ni siquiera después de conocido.',
    SEMI + 'el dolo sí puede perdonarse una vez cometido y conocido por la víctima. Lo que no vale es la renuncia anticipada, como esta.'),
   ('Sí: Alonso la firmó libremente, y los derechos son renunciables.',
    'Incorrecto. La condonación del dolo futuro adolece de objeto ilícito (art. 1465); si se admitiera, esas cláusulas serían de estilo y el dolo quedaría sin sanción.'),
   ('Sí: la renuncia al dolo vale siempre que se haga en forma expresa.',
    'Incorrecto. Que sea expresa no salva una renuncia anticipada: la condonación del dolo futuro no vale (art. 1465).')],
  correcta='A',
  articulos='1465',
  objetivo='Evaluar si el alumno sabe que el dolo solo puede perdonarse una vez conocido por la víctima.',
  respaldo=['II.A.6.5']),

 # T10.6 Sanción del dolo y acción de dolo (3 exámenes: 2)
 dict(sub='T10.6',
  caso='Un corredor, sin que la vendedora Silvia lo sepa, engaña a Héctor para que compre su casa. El contrato es válido, pero Héctor sufre perjuicios por $30.000.000, y gracias al engaño Silvia recibió $12.000.000 más de lo que la casa vale.',
  enunciado='¿Hasta cuánto puede demandarle Héctor a Silvia?',
  opciones=[
   ('Hasta $12.000.000: solo se aprovechó del engaño, sin fraguarlo.',
    'CORRECTO. El art. 1458 inc. 2° da acción contra quienes fraguaron el dolo por el total de los perjuicios, y contra quienes se aprovecharon de él hasta concurrencia del provecho que obtuvieron.'),
   ('Hasta $12.000.000: un contratante nunca responde por hechos de terceros.',
    SEMI + 'Silvia sí responde, no por ser contratante, sino porque se aprovechó del dolo, y por eso solo hasta su provecho (art. 1458 inc. 2°).'),
   ('Hasta $30.000.000: quien gana con el engaño responde igual que su autor.',
    'Incorrecto. Por el total responden quienes fraguaron el dolo; quien solo se aprovechó responde hasta el monto del provecho.'),
   ('Nada: quien no participó en el engaño no tiene que responder de él.',
    'Incorrecto. El art. 1458 inc. 2° da acción también contra quienes se aprovecharon del dolo, hasta el provecho que obtuvieron.')],
  correcta='A',
  articulos='1458',
  objetivo='Evaluar si el alumno sabe que quien solo se aprovechó del dolo responde hasta el monto del provecho.',
  respaldo=['II.A.6.6']),

 dict(sub='T10.6',
  caso='Para venderle su camioneta a Pía, Fernando le mostró un informe mecánico falso; sin él, Pía no habría comprado. Meses después, Fernando se arrepiente del precio y demanda él mismo la nulidad por ese engaño.',
  enunciado='¿Puede Fernando obtener la rescisión?',
  opciones=[
   ('No: nadie puede aprovecharse de su propio dolo.',
    'CORRECTO. La acción rescisoria por dolo la tiene la víctima del engaño. Quien cometió el dolo no puede pedir la rescisión, porque nadie puede aprovecharse de su propio dolo.'),
   ('No: la nulidad relativa solo puede pedirla el comprador.',
    SEMI + 'la nulidad relativa la pide la persona protegida, que puede ser el comprador o el vendedor según el caso. Fernando no puede porque fue quien engañó.'),
   ('Sí: como parte del contrato, siempre puede pedir su nulidad.',
    'Incorrecto. La rescisión por dolo la pide la víctima; quien cometió el dolo no puede alegarlo.'),
   ('Sí: el vicio existe, y cualquiera con interés puede alegarlo.',
    'Incorrecto. Eso se acerca a la nulidad absoluta. En la rescisión por dolo, el titular es la víctima, y nunca quien engañó.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que quien cometió el dolo no puede pedir la rescisión.',
  respaldo=['II.A.6.7']),

 # T11.1 Concepto y clases de fuerza (5 exámenes: 2)
 dict(sub='T11.1',
  caso='Esteban vende su local a Gonzalo. Sabe perfectamente qué vende y por cuánto, pero firma porque Gonzalo le dijo que, si no lo hacía, le rompería las vitrinas de todas sus tiendas.',
  enunciado='¿Qué vicio sufrió Esteban, y qué aspecto de su voluntad afecta?',
  opciones=[
   ('Fuerza: siempre afecta la libertad, aunque sabía bien lo que firmaba.',
    'CORRECTO. La fuerza ataca la libertad: la víctima sabe perfectamente lo que hace, pero no lo hace porque quiera.'),
   ('Fuerza: afecta su conocimiento, porque el miedo le impidió entender.',
    SEMI + 'la fuerza no ataca el conocimiento, como el error y el dolo, sino la libertad. Esteban entendía el acto.'),
   ('Dolo: Gonzalo lo llevó a firmar con un artificio ilícito.',
    'Incorrecto. No hubo engaño: Esteban sabía lo que hacía. Hubo una amenaza, y eso es fuerza.'),
   ('Error: se representó en forma falsa lo que convenía hacer.',
    'Incorrecto. Esteban no se equivocó sobre nada; decidió presionado. Es fuerza, que afecta la libertad.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno identifica la fuerza y sabe que ataca la libertad y no el conocimiento.',
  respaldo=['II.A.7.1']),

 dict(sub='T11.1',
  caso='Dos hombres sujetan a doña Gloria, que se resiste, le toman la mano y la hacen firmar la venta de su departamento. Ella nunca quiso vender.',
  enunciado='¿Qué sanción tiene esa venta?',
  opciones=[
   ('Es discutido: inexistencia o nulidad absoluta, porque no hubo voluntad.',
    'CORRECTO. Es fuerza física: no hay voluntad viciada, sino ausencia de voluntad. El acto es inexistente para quienes aceptan esa sanción, o nulo absolutamente para quienes creen que el Código no la recoge.'),
   ('Inexistencia o nulidad absoluta: es la fuerza más intensa de todas.',
    SEMI + 'la sanción no depende de la intensidad, sino de que en la fuerza física no hay voluntad alguna, solo su apariencia.'),
   ('Nulidad relativa: es un vicio del consentimiento como la fuerza moral.',
    'Incorrecto. La fuerza física no es propiamente un vicio, porque no hay voluntad que viciar. La nulidad relativa es la sanción de la fuerza moral.'),
   ('Ninguna: sin una amenaza de un mal futuro no hay fuerza que vicie el acto.',
    'Incorrecto. Además de la fuerza moral existe la física, que fabrica una apariencia de consentimiento, y su sanción es más grave.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno conoce la sanción discutida de la fuerza física y su fundamento.',
  respaldo=['II.A.7.2', 'II.A.7.6']),

 # T11.2 Requisitos: injusta, grave y determinante (8 exámenes: 2)
 dict(sub='T11.2',
  caso='Ana le prestó $2.000.000 a Ricardo, que no le paga. Ana le escribe: "Si no me pagas este mes, te demando y te embargo el sueldo". Ricardo, asustado, le paga.',
  enunciado='¿Qué valor tiene el pago de Ricardo?',
  opciones=[
   ('Es válido: amenazar con ejercer un derecho nunca es fuerza.',
    'CORRECTO. La fuerza debe ser injusta: el mal amenazado tiene que ser ilegítimo. Demandar y embargar es lo que el crédito le permite hacer a Ana, y amenazar con ejercer un derecho no es fuerza.'),
   ('Es válido: el temor a un juicio no puede impresionar a nadie.',
    SEMI + 'la amenaza de un juicio sí puede asustar. El pago vale porque el mal amenazado es legítimo: falta el requisito de que la fuerza sea injusta.'),
   ('Es nulo relativamente: hubo una amenaza que le produjo temor.',
    'Incorrecto. No basta el temor: la fuerza debe ser injusta, y amenazar con ejercer un derecho no lo es.'),
   ('Es nulo relativamente: toda presión para que alguien pague vicia el pago.',
    'Incorrecto. La presión legítima, como anunciar el ejercicio de un derecho, no es fuerza.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que amenazar con ejercer un derecho no es fuerza, por faltar el requisito de ser injusta.',
  respaldo=['II.A.7.3']),

 dict(sub='T11.2',
  caso='Para que Sofía le venda su parcela, un vecino la amenaza con hacerle daño a Carmen, su vecina y amiga de toda la vida, que la cuidó cuando era niña. Sofía firma por miedo a lo que le pase a Carmen.',
  enunciado='¿Puede haber fuerza que vicie el consentimiento de Sofía?',
  opciones=[
   ('Sí puede, pero Sofía debe probar que la amenaza le produjo justo temor.',
    'CORRECTO. El art. 1456 presume el justo temor solo cuando el mal amenaza al consorte, ascendientes o descendientes. Respecto de otra persona muy querida, la doctrina admite que puede haber fuerza, pero sin presunción.'),
   ('Sí, y el justo temor se presume, como con cualquier persona cercana.',
    SEMI + 'puede haber fuerza, pero la presunción solo opera respecto del consorte, ascendientes y descendientes. Sofía debe probar su temor.'),
   ('No: solo cuenta el mal contra el cónyuge, ascendientes o descendientes.',
    'Incorrecto. La doctrina admite la fuerza cuando se amenaza a otra persona muy querida, aunque sin presunción.'),
   ('No: el mal amenazado tiene que recaer sobre la propia víctima.',
    'Incorrecto. El art. 1456 menciona expresamente a otras personas, y la doctrina extiende la regla a otras personas queridas.')],
  correcta='A',
  articulos='1456',
  objetivo='Evaluar si el alumno sabe que la amenaza a una persona querida no nombrada en el art. 1456 puede ser fuerza, pero sin presunción de justo temor.',
  respaldo=['II.A.7.3']),

 # T11.3 Persona que ejerce la fuerza (2 exámenes: 2)
 dict(sub='T11.3',
  caso='La hermana de Cristóbal, sin que él lo sepa, amenaza a don Raúl con quemarle la bodega si no le vende su terreno a su hermano. Don Raúl vende a Cristóbal, que paga un precio justo.',
  enunciado='¿Puede don Raúl pedir la nulidad de la venta?',
  opciones=[
   ('Sí: basta que la fuerza la emplee cualquier persona (art. 1457).',
    'CORRECTO. Para que la fuerza vicie el consentimiento no es necesario que la ejerza el beneficiado; basta que la haya empleado cualquier persona con el objeto de obtener el consentimiento (art. 1457).'),
   ('Sí: Cristóbal debió saberlo, y eso lo hace autor de la amenaza.',
    SEMI + 'no importa lo que Cristóbal supiera o debiera saber. La venta es nula porque la fuerza vicia aunque la ejerza un tercero.'),
   ('No: igual que en el dolo, debe ejercerla una de las partes.',
    'Incorrecto. Esa es la regla del dolo en los contratos. La fuerza vicia aunque la ejerza un tercero (art. 1457).'),
   ('No: Cristóbal pagó un precio justo y no sabía nada.',
    'Incorrecto. Ni la buena fe del comprador ni el precio justo impiden la nulidad: la fuerza de un tercero vicia el consentimiento.')],
  correcta='A',
  articulos='1457',
  objetivo='Evaluar si el alumno aplica el art. 1457 a la fuerza de un tercero sin conocimiento del beneficiado.',
  respaldo=['II.A.7.4']),

 dict(sub='T11.3',
  caso='En un examen, le preguntan a una alumna si una presión que no viene de ninguna persona, sino de una circunstancia externa, puede viciar el consentimiento para contraer matrimonio.',
  enunciado='¿Qué debería responder?',
  opciones=[
   ('Sí: la ley de matrimonio admite la fuerza de una circunstancia externa.',
    'CORRECTO. La Ley 19.947 considera que falta el consentimiento libre y espontáneo si hubo fuerza ocasionada por una persona o por una circunstancia externa, que haya sido determinante (art. 8 Nº 3).'),
   ('Sí: en todo acto basta una circunstancia externa, según el art. 1457.',
    SEMI + 'en los contratos el art. 1457 exige que la fuerza la emplee una persona, aunque no sea el beneficiado. La circunstancia externa la admite la ley de matrimonio.'),
   ('No: en el matrimonio la fuerza debe ejercerla el otro contrayente.',
    'Incorrecto. En el matrimonio la regla es más amplia, no más estricta: basta incluso una circunstancia externa.'),
   ('No: la fuerza siempre exige una persona que amenace a la víctima.',
    'Incorrecto. La Ley de Matrimonio Civil admite expresamente la fuerza ocasionada por una circunstancia externa.')],
  correcta='A',
  articulos='1457, Ley 19.947 art. 8',
  objetivo='Evaluar si el alumno sabe que en el matrimonio la fuerza puede provenir de una circunstancia externa.',
  respaldo=['II.A.7.4']),

 # T11.4 Prueba, efectos y prescripción de la acción (1 examen: 2)
 dict(sub='T11.4',
  caso='Luciano demanda la nulidad de la venta de su furgón porque el comprador lo amenazó durante semanas. Ofrece como prueba a dos vecinos que oyeron las amenazas.',
  enunciado='¿Puede probar la fuerza con esos testigos?',
  opciones=[
   ('Sí: la fuerza es un hecho y puede probarse por cualquier medio.',
    'CORRECTO. Debe probarla quien la alega, y como se trata de acreditar un hecho, puede usar cualquier medio de prueba que la ley admita, incluidos los testigos.'),
   ('Sí: la fuerza se presume, y los testigos solo la confirman.',
    SEMI + 'la fuerza no se presume: debe probarla quien la alega. Los testigos sirven porque es un hecho que admite cualquier medio de prueba.'),
   ('No: las amenazas solo pueden probarse con documentos.',
    'Incorrecto. La fuerza puede acreditarse por cualquier medio que la ley admita, incluidos los testigos.'),
   ('No: los testigos no sirven si la venta supera cierto monto.',
    'Incorrecto. Esa limitación rige para probar actos o contratos, no hechos como una amenaza: la fuerza es un hecho y puede probarse por cualquier medio, incluidos los testigos.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la fuerza la prueba quien la alega, por cualquier medio.',
  respaldo=['II.A.7.5']),

 dict(sub='T11.4',
  caso='Elena vendió su local en mayo de 2018 bajo amenazas del comprador, que continuaron hasta que él se fue del país en mayo de 2023. Elena consulta en marzo de 2025.',
  enunciado='¿Puede todavía pedir la rescisión?',
  opciones=[
   ('Sí: en la fuerza, los cuatro años corren desde que cesó, no desde la venta.',
    'CORRECTO. La acción rescisoria por fuerza prescribe en cuatro años contados desde el día en que la fuerza hubiere cesado (art. 1691 inc. 2°). Elena tiene plazo hasta mayo de 2027.'),
   ('Sí: la acción por fuerza no prescribe mientras viva la víctima.',
    SEMI + 'la acción sí prescribe, en cuatro años; lo especial es que se cuentan desde que cesó la fuerza.'),
   ('No: los cuatro años corren siempre desde la celebración del contrato.',
    'Incorrecto. Eso rige para el dolo y el error. En la fuerza, el plazo se cuenta desde que cesó (art. 1691 inc. 2°).'),
   ('No: la acción prescribió a los cinco años de la venta, en mayo de 2023.',
    'Incorrecto. El plazo es de cuatro años, y en la fuerza se cuenta desde que cesó la violencia.')],
  correcta='A',
  articulos='1691',
  objetivo='Evaluar si el alumno aplica el cómputo del plazo de la acción por fuerza desde que esta cesó.',
  respaldo=['II.A.7.7']),

 # T11.5 Temor reverencial (0 exámenes: 2)
 dict(sub='T11.5',
  caso='Joaquín firma como fiador del crédito de su abuela solo porque no quiere que ella se moleste con él. La abuela nunca lo amenazó ni lo presionó.',
  enunciado='¿Qué valor tiene la fianza de Joaquín?',
  opciones=[
   ('Es válida: el solo temor reverencial no vicia el consentimiento.',
    'CORRECTO. El temor reverencial, el solo temor de desagradar a las personas a quienes se debe sumisión y respeto, no basta para viciar el consentimiento (art. 1456 inc. 2°).'),
   ('Es válida: entre parientes no puede haber nunca fuerza que vicie.',
    SEMI + 'entre parientes sí puede haber fuerza, si hay una violencia injusta, grave y determinante. Aquí no la hubo: solo temor reverencial.'),
   ('Es nula: quien debe respeto a otra persona no actúa libremente.',
    'Incorrecto. El solo temor de desagradar no basta para viciar el consentimiento (art. 1456 inc. 2°).'),
   ('Es nula: el temor de desagradar a una abuela es una fuerza grave.',
    'Incorrecto. La ley excluye expresamente ese temor: el temor reverencial no vicia el consentimiento.')],
  correcta='A',
  articulos='1456',
  objetivo='Evaluar si el alumno sabe que el solo temor reverencial no vicia el consentimiento.',
  respaldo=['II.A.7.8']),

 dict(sub='T11.5',
  caso='Antes de morir, don Mario le pidió a su hija Paz que prometiera entregar ciertos bienes a una persona que la ley declara incapaz de sucederlo. Paz prometió solo para no desagradarlo, y después de la muerte no entregó nada. Otros herederos piden que se la declare indigna.',
  enunciado='¿Puede declararse indigna a Paz?',
  opciones=[
   ('No: la causal no se alega contra quien prometió por temor reverencial.',
    'CORRECTO. La indignidad del que prometió hacer llegar bienes a un incapaz no puede alegarse contra quien fue inducido por temor reverencial, a menos que haya ejecutado la promesa (art. 972). Paz no la ejecutó.'),
   ('No: las promesas hechas a un moribundo no producen efecto alguno.',
    SEMI + 'no hay una regla así. Paz no es indigna porque prometió por temor reverencial y no ejecutó la promesa (art. 972).'),
   ('Sí: prometió al difunto entregar bienes a un incapaz de suceder.',
    'Incorrecto. El art. 972 excluye a quien prometió por temor reverencial, salvo que haya ejecutado la promesa.'),
   ('Sí: el temor reverencial no produce efectos en el Código Civil.',
    'Incorrecto. Por regla general no los produce, pero el Código lo toma en cuenta en la indignidad del art. 972.')],
  correcta='A',
  articulos='972',
  objetivo='Evaluar si el alumno aplica la regla del art. 972 sobre el temor reverencial en la indignidad.',
  respaldo=['II.A.7.8']),

 # T12.1 Concepto de lesión (2 exámenes: 2)
 dict(sub='T12.1',
  caso='Una alumna compara tres actos: (1) Laura regala una casa a su sobrina; (2) Marco compra en $1.000.000 toda la pesca de una salida, sea mucha, poca o nada, y sale poca; (3) Hugo vende su local en un tercio de lo que vale.',
  enunciado='¿En cuál de ellos puede plantearse técnicamente una lesión?',
  opciones=[
   ('En la venta de Hugo: es un contrato oneroso conmutativo.',
    'CORRECTO. La lesión es el perjuicio pecuniario de una parte en un contrato oneroso conmutativo, cuyas prestaciones la ley mira como equivalentes. Quedan fuera los actos gratuitos y los aleatorios.'),
   ('En la venta de Hugo: toda venta bajo el valor es siempre nula.',
    SEMI + 'una venta bajo el valor no es nula por eso solo. Es en la venta donde puede plantearse la lesión porque es onerosa conmutativa, y solo en los casos que la ley señala.'),
   ('En el regalo de Laura: ella da todo y no recibe nada a cambio.',
    'Incorrecto. En los actos gratuitos el gravamen recae desde el inicio en una sola parte: no hay prestaciones equivalentes que comparar.'),
   ('En la compra de Marco: pagó más de lo que valió la pesca.',
    'Incorrecto. Es un contrato aleatorio: lo que se compró fue una contingencia incierta, no una prestación medible.')],
  correcta='A',
  articulos='',
  objetivo='Evaluar si el alumno sabe que la lesión se da en los contratos onerosos conmutativos y no en los gratuitos ni aleatorios.',
  respaldo=['IV.C.1']),

 dict(sub='T12.1',
  caso='Clemente pagó por un campo más del doble de su justo precio. El vendedor no le mintió ni se aprovechó de su inexperiencia: Clemente ofreció esa cifra por su cuenta.',
  enunciado='¿Impide eso que haya lesión en el Código chileno?',
  opciones=[
   ('No: en Chile basta el desequilibrio objetivo entre las prestaciones.',
    'CORRECTO. En Chile la lesión opera con un criterio objetivo: basta que la desproporción supere lo que la ley tolera, sin que importe si el beneficiado se aprovechó del otro.'),
   ('No: en Chile solo el vendedor puede sufrir lesión en la compraventa.',
    SEMI + 'el comprador también puede sufrir lesión enorme (art. 1889). Lo que importa es que en Chile basta el desequilibrio objetivo.'),
   ('Sí: la lesión exige que se explote la inexperiencia de la víctima.',
    'Incorrecto. El Código chileno no exige que se explote la inexperiencia de la víctima: basta el desequilibrio objetivo.'),
   ('Sí: la lesión es un vicio del consentimiento, como el dolo.',
    'Incorrecto. La doctrina nacional coincide ampliamente en que la lesión no es un vicio del consentimiento, salvo en la aceptación de una herencia.')],
  correcta='A',
  articulos='1889',
  objetivo='Evaluar si el alumno sabe que en Chile la lesión opera con un criterio objetivo, sin exigir la explotación de la víctima.',
  respaldo=['IV.C.1', 'IV.C.2', 'IV.C.3']),

 # T12.2 ¿Es la lesión un vicio del consentimiento? (3 exámenes: 2)
 dict(sub='T12.2',
  caso='En un examen oral, el examinador pregunta si la lesión es un vicio del consentimiento en el Código Civil chileno.',
  enunciado='¿Qué debería responder el alumno?',
  opciones=[
   ('No, salvo en la aceptación de una herencia: opera de forma objetiva.',
    'CORRECTO. El art. 1451 no la incluye, y la doctrina nacional coincide ampliamente en que no es un vicio: opera con criterios objetivos y solo en los casos que la ley señala. La excepción es la aceptación de una herencia (art. 1234).'),
   ('No: el Código Civil no regula la lesión en ningún caso concreto.',
    SEMI + 'el Código sí la regula, caso por caso. No es un vicio porque opera de forma objetiva y el art. 1451 no la incluye.'),
   ('Sí: es el cuarto vicio que enumera el art. 1451, después del dolo.',
    'Incorrecto. El art. 1451 enumera solo el error, la fuerza y el dolo.'),
   ('Sí: siempre supone un error de la víctima sobre el valor de la cosa.',
    'Incorrecto. En Chile la lesión opera con criterios objetivos. Solo en la aceptación de una herencia supone ignorar algo.')],
  correcta='A',
  articulos='1234, 1451',
  objetivo='Evaluar si el alumno sabe que la lesión no es un vicio del consentimiento en Chile, salvo en la aceptación de una herencia.',
  respaldo=['IV.C.2', 'IV.C.3']),

 dict(sub='T12.2',
  caso='En el mismo examen le preguntan al alumno por la posición minoritaria que sí considera la lesión un vicio del consentimiento en el Código chileno.',
  enunciado='¿Dentro de qué vicio la incluye esa posición?',
  opciones=[
   ('En el error sustancial, sobre la calidad esencial de la prestación.',
    'CORRECTO. Para esa posición, si la magnitud de las prestaciones es esencialmente distinta de lo creído, hay error sobre la calidad esencial del objeto (art. 1454), entendido como la prestación (art. 1460).'),
   ('En el error esencial, porque la víctima se equivoca sobre la cosa.',
    'Incorrecto. No la incluye en el error esencial, que recae sobre la especie del acto o la identidad de la cosa, sino en el error sustancial: la magnitud de la prestación es esencialmente distinta de lo creído (art. 1454).'),
   ('En la fuerza, porque la necesidad de dinero presiona a la víctima.',
    'Incorrecto. La necesidad como vicio autónomo es una variante del criterio subjetivo, no la posición minoritaria chilena, que la incluye en el error.'),
   ('En el dolo, porque el beneficiado engaña sobre el valor de la cosa.',
    'Incorrecto. La posición minoritaria no exige engaño: la incluye en el error sustancial (art. 1454).')],
  correcta='A',
  articulos='1454, 1460',
  objetivo='Evaluar si el alumno conoce la posición minoritaria que incluye la lesión en el error sustancial.',
  respaldo=['IV.C.2']),

 # T12.3 Casos de lesión en el Código Civil (2 exámenes: 2)
 dict(sub='T12.3',
  caso='En una compraventa voluntaria de una casa, Martina pagó $260.000.000. El justo precio de la casa, al tiempo del contrato, era de $125.000.000.',
  enunciado='¿Sufrió Martina lesión enorme?',
  opciones=[
   ('Sí: el justo precio es inferior a la mitad de lo que pagó.',
    'CORRECTO. El comprador sufre lesión enorme cuando el justo precio es inferior a la mitad del precio que paga (art. 1889). La mitad de $260.000.000 es $130.000.000, y el justo precio era $125.000.000.'),
   ('Sí: pagó más de lo que valía, y eso basta en los inmuebles.',
    SEMI + 'no basta pagar más: el justo precio debe ser inferior a la mitad de lo pagado (art. 1889), lo que aquí ocurre.'),
   ('No: solo el vendedor puede sufrir lesión enorme en la venta.',
    'Incorrecto. El art. 1889 regula la lesión enorme del vendedor y la del comprador.'),
   ('No: el justo precio de la casa supera la mitad de lo que pagó.',
    'Incorrecto. La mitad de $260.000.000 es $130.000.000, y el justo precio ($125.000.000) es inferior.')],
  correcta='A',
  articulos='1889',
  objetivo='Evaluar si el alumno aplica con cifras la regla del art. 1889 para el comprador.',
  respaldo=['IV.C.3']),

 dict(sub='T12.3',
  caso='En un mutuo (préstamo de dinero que se devuelve con intereses) se pactó un interés de 32% anual. El interés corriente al tiempo del contrato era de 20%.',
  enunciado='¿Qué ocurre con el interés pactado?',
  opciones=[
   ('Se reduce al 20%: el interés pactado sí excede el límite que establece la ley.',
    'CORRECTO. Si el interés convencional excede en una mitad al corriente al tiempo de la convención (aquí, el límite es 30%), el juez lo reduce a ese interés corriente (art. 2206).'),
   ('Se reduce al 20%: todo interés sobre el corriente es ilícito.',
    SEMI + 'se puede pactar un interés superior al corriente; lo que no se tolera es que lo exceda en una mitad.'),
   ('Se reduce al 30%: el máximo es una vez y media el corriente.',
    'Incorrecto. Una vez y media el corriente es el límite, pero si se excede el juez reduce el interés al corriente, no al límite (art. 2206).'),
   ('Vale el 32%: el interés pactado no excede el límite que establece la ley.',
    'Incorrecto. El límite es el interés corriente aumentado en una mitad, es decir, 30%. El 32% pactado lo excede, y el juez lo reduce al corriente (art. 2206).')],
  correcta='A',
  articulos='2206',
  objetivo='Evaluar si el alumno aplica la regla de la lesión en el mutuo (art. 2206).',
  respaldo=['IV.C.3']),

 # T12.4 Sanción de la lesión (1 examen: 2)
 dict(sub='T12.4',
  caso='Raquel vendió su casa en menos de la mitad del justo precio y el juez pronunció la rescisión. El comprador, Vicente, quiere quedarse con la casa.',
  enunciado='¿Puede Vicente evitar devolverla?',
  opciones=[
   ('Sí: puede completar el justo precio con deducción de una décima parte.',
    'CORRECTO. Pronunciada la rescisión, el comprador puede allanarse a ella o completar el justo precio con deducción de una décima parte (art. 1890).'),
   ('Sí: puede pagar la diferencia completa, pero solo antes de la sentencia.',
    SEMI + 'la facultad se ejerce después de pronunciada la rescisión, y el comprador completa el justo precio con deducción de una décima parte (art. 1890).'),
   ('No: declarada la lesión enorme, ya no se puede completar el justo precio.',
    'Incorrecto. La ley le da al beneficiado una salida justamente después de pronunciada la rescisión (art. 1890).'),
   ('No: solo el vendedor puede evitar la rescisión, devolviendo el exceso.',
    'Incorrecto. El art. 1890 da una salida a los dos: el comprador completa el justo precio con deducción de una décima parte, y el vendedor devuelve el exceso aumentado en una décima.')],
  correcta='A',
  articulos='1890',
  objetivo='Evaluar si el alumno conoce la facultad del comprador del art. 1890 para evitar la restitución.',
  respaldo=['IV.C.3', 'IV.C.4']),

 dict(sub='T12.4',
  caso='Mateo y Lorena permutaron dos parcelas (cada uno dio una a cambio de la otra). La de Mateo valía más del doble que la de Lorena, y Mateo obtiene la rescisión. Lorena ofrece pagarle la diferencia en dinero para conservar la parcela.',
  enunciado='¿Puede Lorena evitar así la rescisión?',
  opciones=[
   ('No: en la permuta nunca hay un precio en dinero que completar.',
    'CORRECTO. La permuta toma de la compraventa la lesión enorme (art. 1900), pero no el mecanismo para evitar la rescisión completando el precio: se intercambian dos especies, y no hay suma de dinero que completar.'),
   ('No: la permuta no admite en ningún caso la rescisión por lesión.',
    SEMI + 'la permuta sí admite la lesión enorme (art. 1900). Lo que no admite es el mecanismo de completar el precio.'),
   ('Sí: la permuta se rige en todo por las reglas de la compraventa.',
    'Incorrecto. Solo toma las reglas de la compraventa que no choquen con su naturaleza (art. 1900), y el mecanismo de completar el precio choca con ella.'),
   ('Sí: siempre puede pagar en dinero la diferencia de valor.',
    'Incorrecto. En la permuta se intercambian dos especies, y no hay un precio en dinero que completar.')],
  correcta='A',
  articulos='1900',
  objetivo='Evaluar si el alumno sabe que la permuta admite la lesión enorme, pero no el mecanismo de completar el precio.',
  respaldo=['IV.C.3']),
]

# Las tres opciones no correctas se redactaron en el orden [semi correcta, incorrecta, incorrecta]:
# se rotan según el número del ítem, para que la semi correcta (que comparte la conclusión de la
# correcta) no quede siempre junto a ella en la misma letra.
for _n, _it in enumerate(ITEMS):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _k = (_n * 2) % 3
    _ops = _ops[_k:] + _ops[:_k]
    _ops.insert(_i, _ok)
    _it['opciones'] = _ops

POSICION = 'CADBBDACDACBDBACABDCADBCBDACBDA'
assert len(POSICION) == len(ITEMS)
for _it, _destino in zip(ITEMS, POSICION):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _ops.insert('ABCD'.index(_destino), _ok)
    _it['opciones'], _it['correcta'] = _ops, _destino

INFORME = dict(
 titulo='Discriminación MC · Tanda 6: Dolo, fuerza y lesión',
 puntos=[
  ('Concepto de dolo (II.A.6.1)', 'Simple mentira; dolo en el cumplimiento.'),
  ('Clases (II.A.6.2)', 'Reticencia; dolo incidental.'),
  ('Cuándo vicia (II.A.6.3)', 'Dolo de un tercero en un contrato; aceptación de herencia; renuncia a los gananciales; "aparezca claramente".'),
  ('Prueba (II.A.6.4)', 'Quién prueba; ocultación del testamento.'),
  ('Condonación (II.A.6.5)', 'Cláusula de renuncia firmada sin conocer el engaño.'),
  ('Sanción y acción (II.A.6.6 y 6.7)', 'Quien se aprovechó responde hasta el provecho; el autor del dolo no puede pedir la rescisión.'),
  ('Fuerza (II.A.7)', 'Libertad; sanción de la fuerza física; ejercicio de un derecho; persona querida; tercero; matrimonio; testigos; plazo; temor reverencial y art. 972.'),
  ('Lesión (IV.C)', 'Contratos onerosos conmutativos; criterio objetivo; no es vicio; tesis minoritaria; art. 1889; art. 2206; art. 1890; permuta.'),
 ],
 cobertura=[],
 revisar=[],
 avisos=[],
 redundancia='',
)
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]

# Datos del informe (agregados al armar la tanda 6)
INFORME['revisar'] = [('aj-mc-125', 'Punto discutido: la simple mentira. La correcta dice "en principio no".'), ('aj-mc-132', '"Aparezca claramente": el juez no tiene claro que el engaño fuera determinante.'), ('aj-mc-136', 'Quien solo se aprovechó del dolo responde hasta el provecho ($12.000.000 frente a $30.000.000).'), ('aj-mc-137', 'Quien cometió el dolo no puede pedir la rescisión. La "semi correcta" dice que solo puede pedirla el comprador.'), ('aj-mc-139', 'Sanción de la fuerza física: la correcta es "es discutido".'), ('aj-mc-141', 'Amenaza a una amiga que la ley no nombra: puede haber fuerza, pero sin presunción.'), ('aj-mc-143', 'Matrimonio y circunstancia externa: el caso es una pregunta de examen, sin hechos.'), ('aj-mc-145', 'Plazo de la fuerza cuando las amenazas siguieron cinco años.'), ('aj-mc-151', 'Posición minoritaria sobre la lesión, sin nombrar al autor.'), ('aj-mc-153', 'Mutuo: el distractor "se reduce al 30%" confunde el límite con el interés al que se reduce.'), ('aj-mc-154', 'Art. 1890: la semi correcta pone la facultad antes de la sentencia.')]
INFORME['avisos'] = ['<b>Tanda 6, tres temas:</b> Dolo (tema 10), Fuerza (tema 11) y Lesión (tema 23). 124 preguntas nuevas entre los cuatro tipos, 31 por tipo. Este informe es el de un tipo; los otros tres están en la página índice de la tanda.', '<b>Cantidad:</b> 4 en el único subtema con 10 o más exámenes (cuándo el dolo vicia el consentimiento) y 2 en el resto. La condonación del dolo lleva 1 por tipo: el art. 1465 ya se preguntó en los cuatro tipos de la tanda 5 (objeto ilícito), y aquí solo cabe el ángulo del vicio (el perdón exige que la víctima ya conozca el engaño).', '<b>Revisión de 1 de cada 3:</b> la lista "Qué revisar" tiene 11 de las 31. Con lo que encuentres hago una pasada por las 124.', '<b>Posición de la correcta:</b> 8 en A, 8 en B, 7 en C y 8 en D. En cada pregunta una opción llega a la conclusión correcta por una razón equivocada (las "semi correctas"), y su letra también varía (8 en A, 7 en B, 10 en C y 6 en D): la opción A tiene la conclusión correcta en 16 de 31, no en todas.', '<b>Pistas de forma controladas:</b> la correcta es la opción más larga en 10 de 31 (por azar serían 8), y "siempre", "nunca", "solo", "todo" y "cualquier" aparecen también en opciones correctas.', '<b>Ninguna pregunta en negativo:</b> espero tu opinión sobre <code>aj-mc-110</code> (tanda 5) antes de usar ese formato otra vez.']
INFORME['redundancia'] = 'Dentro de este tipo, ninguna pregunta repite el punto de otra, ni los de Nulidad o la tanda 5 (el perdón expreso del dolo ya cometido se preguntó en la tanda 5; aquí se pregunta la cláusula firmada sin conocer el engaño). Entre tipos sí hay puntos repetidos, por la decisión del 28 de noviembre.'
