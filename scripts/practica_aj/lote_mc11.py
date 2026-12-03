# Evaluación de Acto Jurídico, tanda 10: Efectos del acto (tema 17), inexistencia (tema 19),
# efectos de la nulidad (tema 22) y simulación (tema 24). Discriminación MC.
# Mismos criterios y cantidades que lote_aplic10.py (27). Criterios de lote_mc10.py: el caso da
# hechos y no calificaciones; distractores que son errores jurídicos reales; en cada pregunta una
# opción llega a la conclusión correcta por una razón equivocada (la "semi correcta"), y su letra
# también rota; todas las opciones con el formato "Conclusión: razón"; paridad de extensión;
# palabras absolutas repartidas entre correctas e incorrectas.
# Tres preguntas en negativo: los terceros relativos (T18.2), los rasgos de la inexistencia según
# sus defensores (T20.1) y las excepciones a la reivindicación contra terceros (T23.2).
# No se repite lo que este tipo ya preguntó: el fraude frente a la simulación (aj-mc de la tanda
# 8), el art. 1468 (aj-mc de la tanda 4), la nulidad que no opera de pleno derecho (tanda 2).
# La posición de la correcta se reparte al final con POSICION: las opciones se redactan con la
# correcta primero y después [semi correcta, incorrecta, incorrecta].
#
# Formato de cada ítem: el mismo de lote_mc1.py.
TABLA = 'Discriminación MC'
PREFIJO = 'aj-mc'

SEMI = 'Incorrecto. Llega a la conclusión correcta por una razón equivocada: '

ITEMS = [
 # T18.1 (1)
 dict(sub='T18.1',
  caso='Eusebio le vende a Marisol una bicicleta de carrera. El contrato no dice nada sobre qué pasa si un tercero aparece después reclamando la bicicleta como suya. Un mes más tarde, un tercero demuestra ser el dueño y se la lleva.',
  enunciado='¿Responde Eusebio frente a Marisol por haber perdido la bicicleta?',
  opciones=[
   ('Sí: el saneamiento de la evicción es un efecto natural, que rige sin cláusula.',
    'CORRECTO. Los efectos naturales los establece la ley y rigen aunque nada se diga; las partes solo pueden eliminarlos con una cláusula especial. El saneamiento de la evicción es uno de ellos en la compraventa.'),
   ('Sí: el saneamiento de la evicción es un efecto esencial que nadie puede excluir.',
    SEMI + 'el saneamiento es un efecto natural, no esencial: las partes pueden eliminarlo con una cláusula especial.'),
   ('No: es un efecto accidental, y las partes no lo incorporaron al contrato.',
    'Incorrecto. Los accidentales son los que la ley no prevé, como el pacto comisorio; el saneamiento sí lo establece la ley.'),
   ('No: los efectos del contrato son solo los que las partes escriben en él.',
    'Incorrecto. Hay efectos que establece la ley aunque las partes nada digan: los esenciales y los naturales.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno identifica el saneamiento de la evicción como efecto natural que rige sin cláusula.',
  respaldo=['III.1']),

 # T18.2 (2). En negativo.
 dict(sub='T18.2',
  caso='Rebeca, que tiene varias deudas, vende su casa a Ramiro. Piensan en el contrato cuatro personas que no lo firmaron: Leonel, acreedor de Rebeca; Otilia, hija y única heredera de Rebeca; Dalmiro, que después le compra la casa a Ramiro, y Celedonio, un vecino de Rebeca sin ningún vínculo jurídico con ella ni con Ramiro.',
  enunciado='¿Cuál de estas personas NO es un tercero relativo respecto de la compraventa?',
  opciones=[
   ('Celedonio: no tiene ni tendrá vínculos jurídicos con las partes.',
    'CORRECTO. Es un tercero absoluto: completamente ajeno, sin vínculo actual ni futuro con las partes. Para él el acto no produce efectos.'),
   ('Celedonio: no vive en la casa ni tiene ningún interés en comprarla.',
    SEMI + 'lo que decide no es su interés de hecho, sino que no tiene ni tendrá relaciones jurídicas con las partes.'),
   ('Leonel: un acreedor no tiene relación con los bienes de su deudor.',
    'Incorrecto. El patrimonio del deudor responde de sus deudas (prenda general): el acreedor es un tercero relativo, con derechos auxiliares.'),
   ('Dalmiro: el que adquiere después nunca queda alcanzado por el acto.',
    'Incorrecto. Es causahabiente a título singular: puede verse alcanzado por los actos de su antecesor sobre el bien que recibe.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno distingue al tercero absoluto de los terceros relativos (pregunta en negativo).',
  respaldo=['III.2.2']),

 dict(sub='T18.2',
  caso='Una sociedad compra una camioneta. En el contrato firman: el gerente de la sociedad, que actúa por ella con poder suficiente; el vendedor, y dos testigos. La escritura la autoriza una notaria.',
  enunciado='¿Quiénes son las partes del contrato?',
  opciones=[
   ('La sociedad y el vendedor: es parte quien quiere el acto, por sí o representado.',
    'CORRECTO. Parte es la persona que, personalmente o representada, concurre a la formación del acto. La sociedad compra por medio de su gerente; la notaria y los testigos no quieren comprar ni vender.'),
   ('La sociedad y el vendedor: los demás no pagan ni reciben nada del contrato.',
    SEMI + 'lo que define a la parte es haber generado el acto con su voluntad, no pagar o recibir algo.'),
   ('El gerente y el vendedor: parte es quien firma personalmente el contrato.',
    'Incorrecto. El gerente actúa como representante; la parte es la sociedad representada, aunque no firme por sí.'),
   ('Todos los que firman: el gerente, el vendedor, los testigos y la notaria.',
    'Incorrecto. Haber estado presente o firmado no convierte en parte: la notaria y los testigos no quisieron celebrar el acto.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno identifica a las partes de un contrato con representante, testigos y notario.',
  respaldo=['III.2.1']),

 # T18.3 (2)
 dict(sub='T18.3',
  caso='Hortensia contrata con una academia de música para que le den un año de clases de violín a su nieta Nayeli, de 15 años. Hortensia paga todo. Al empezar el año, la academia se niega a recibir a Nayeli.',
  enunciado='¿Quién puede demandar a la academia el cumplimiento de las clases?',
  opciones=[
   ('Solo Nayeli: en la estipulación a favor de otro, solo el beneficiario demanda.',
    'CORRECTO. Es una estipulación a favor de otro (art. 1449): las partes son el estipulante y el promitente, pero solo el beneficiario puede demandar lo estipulado.'),
   ('Solo Nayeli: ella es la parte del contrato, porque es quien recibe las clases.',
    SEMI + 'Nayeli no es parte; las partes son Hortensia y la academia. Pero solo ella puede demandar lo estipulado (art. 1449).'),
   ('Solo Hortensia: por el efecto relativo, solo quien contrató puede exigir.',
    'Incorrecto. La estipulación a favor de otro es justamente el caso en que solo el tercero beneficiario puede demandar lo estipulado.'),
   ('Ambas: cualquiera de las dos puede exigir el cumplimiento y pedir la resolución.',
    'Incorrecto. El estipulante no puede demandar lo estipulado, y el beneficiario no puede pedir la resolución.')],
  correcta='A', articulos='1449',
  objetivo='Evaluar si el alumno aplica la estipulación a favor de otro y quién puede demandar lo estipulado.',
  respaldo=['III.3.2']),

 dict(sub='T18.3',
  caso='Fidel y Pascual se obligaron solidariamente a pagarle $12.000.000 a Rosario. Después, Rosario acuerda solo con Fidel reemplazar esa deuda por una nueva, distinta, extinguiendo la anterior (una novación). Pascual no participó ni consintió. Al no recibir el pago de la nueva deuda, Rosario demanda a Pascual.',
  enunciado='¿Debe pagar Pascual?',
  opciones=[
   ('No: la novación libera a los codeudores solidarios que no accedieron.',
    'CORRECTO. Lo dispone el art. 1645, y es una excepción clara al efecto relativo: un contrato en que Pascual no fue parte extingue su obligación.'),
   ('No: por el efecto relativo, un contrato ajeno no puede tocar sus deudas.',
    SEMI + 'precisamente aquí un contrato ajeno sí afecta su obligación: el art. 1645 es una excepción al efecto relativo.'),
   ('Sí: como codeudor solidario responde de la nueva deuda por el total.',
    'Incorrecto. La nueva obligación nació de la novación, en que Pascual no participó; la antigua se extinguió y él quedó libre.'),
   ('Sí: la novación solo produce efectos entre Rosario y Fidel, que la acordaron.',
    'Incorrecto. El art. 1645 hace que la novación libere a los codeudores solidarios que no accedieron, aunque no fueron parte.')],
  correcta='A', articulos='1645',
  objetivo='Evaluar si el alumno aplica el art. 1645 como excepción al efecto relativo.',
  respaldo=['III.3.2']),

 # T18.4 (2)
 dict(sub='T18.4',
  caso='Un laboratorio tiene un contrato de exclusividad con un distribuidor. Un laboratorio competidor, que conoce perfectamente ese contrato, le ofrece al distribuidor una comisión mayor para que lo deje de lado y venda sus productos, con el propósito declarado en correos internos de "sacar al rival del mercado". El distribuidor incumple.',
  enunciado='¿Responde el laboratorio competidor frente al primer laboratorio?',
  opciones=[
   ('Sí: conocía el contrato y actuó con dolo, que aquí está probado por los correos.',
    'CORRECTO. Es la interferencia en contratos ajenos: la doctrina mayoritaria exige que el tercero conozca el contrato y actúe con dolo, que aquí está probado por los correos (el dolo no se presume, art. 1459).'),
   ('Sí: el efecto relativo lo convierte en deudor del contrato de exclusividad.',
    SEMI + 'el tercero no pasa a ser deudor del contrato ajeno; responde por interferir en él, conociéndolo y con dolo.'),
   ('No: el competidor no fue parte, y un contrato ajeno no existe para él.',
    'Incorrecto. El contrato es un hecho social que existe para todos, y el tercero que interfiere en él puede responder.'),
   ('No: bastaba que conociera el contrato, pero el dolo debió presumirse.',
    'Incorrecto. El dolo no se presume: debe probarlo quien demanda (art. 1459). Aquí sí está probado, y el competidor responde.')],
  correcta='A', articulos='1459',
  objetivo='Evaluar si el alumno aplica los requisitos de la responsabilidad del tercero que interfiere en un contrato ajeno.',
  respaldo=['III.3.3']),

 dict(sub='T18.4',
  caso='Tras un accidente de tránsito, la víctima revisa un contrato celebrado entre otras dos empresas, en que una de ellas asume la operación de los buses de la otra, para decidir a cuál demandar.',
  enunciado='¿Qué afirmación sobre el uso de ese contrato por la víctima es correcta?',
  opciones=[
   ('Puede invocarlo como hecho social, sin volverse acreedora de sus obligaciones.',
    'CORRECTO. Es el efecto absoluto, indirecto o erga omnes del contrato: un tercero puede invocarlo, por ejemplo para determinar contra quién demandar, sin que eso sea una excepción al efecto relativo.'),
   ('Puede invocarlo, porque es una excepción al efecto relativo que la hace acreedora.',
    SEMI + 'el efecto absoluto no es una excepción al efecto relativo ni hace al tercero acreedor del contrato.'),
   ('No puede invocarlo: el efecto relativo impide que el contrato exista para ella.',
    'Incorrecto. El contrato no crea obligaciones para terceros, pero existe para todos como hecho social.'),
   ('No puede invocarlo, salvo que el contrato se haya inscrito en un registro público.',
    'Incorrecto. El efecto absoluto del contrato no depende de una inscripción: deriva de que es un hecho social.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno distingue el efecto absoluto del contrato de una excepción al efecto relativo.',
  respaldo=['III.3.3']),

 # T20.1 (2). En negativo.
 dict(sub='T20.1',
  caso='Un grupo de estudio repasa la teoría de la inexistencia jurídica tal como la exponen quienes la sostienen.',
  enunciado='¿Cuál de estas afirmaciones NO corresponde a lo que sostienen los defensores de la inexistencia?',
  opciones=[
   ('Que el inexistente produce efectos mientras un juez no lo constate.',
    'CORRECTO. Es lo contrario: el inexistente no produce efecto alguno. Es el acto nulo el que produce sus efectos mientras no se declare.'),
   ('Que la acción para pedir que se la constate sería imprescriptible.',
    'Incorrecto. Es una de las tres consecuencias que le atribuyen: opera de pleno derecho, no se sanea y la acción sería imprescriptible.'),
   ('Que el acto existe material o físicamente, pero no para el Derecho.',
    'Incorrecto. Es lo que sostienen: la inexistencia supone que el acto ocurrió en los hechos.'),
   ('Que opera de pleno derecho y no es susceptible de saneamiento alguno.',
    'Incorrecto. Son dos de las consecuencias que derivan de la carencia total de existencia jurídica.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno conoce las características que atribuyen a la inexistencia sus defensores (pregunta en negativo).',
  respaldo=['IV.A.1', 'IV.A.3']),

 dict(sub='T20.1',
  caso='En una clase se pregunta para qué problema se formuló originalmente la teoría de la inexistencia jurídica.',
  enunciado='¿Cuál es la respuesta correcta?',
  opciones=[
   ('Para el matrimonio, ante el axioma francés de no hay nulidad sin texto.',
    'CORRECTO. Nació a principios del siglo XIX comentando el Código francés: sin texto expreso, ciertos matrimonios no podían declararse nulos, y se sostuvo que sencillamente no existían. Después se extendió a los actos patrimoniales.'),
   ('Para el matrimonio, porque el Código francés regulaba la inexistencia.',
    SEMI + 'el Código francés no regulaba la inexistencia: la creó la doctrina, justamente porque no había texto que declarara nulos esos matrimonios.'),
   ('Para los contratos sin precio, y después se extendió al matrimonio.',
    'Incorrecto. El orden es el inverso: nació a propósito del matrimonio y después se extendió a los actos patrimoniales.'),
   ('Para los actos de los dementes, que no tenían ninguna sanción expresa.',
    'Incorrecto. No nació para los incapaces, sino para el matrimonio; en Chile, sus actos tienen nulidad absoluta expresa.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno conoce el origen de la teoría de la inexistencia.',
  respaldo=['IV.A.2']),

 # T20.2 (2)
 dict(sub='T20.2',
  caso='Dos años después de firmar una compraventa sobre una cosa que no existía, las partes otorgan una escritura en que la "ratifican" para que valga desde su celebración.',
  enunciado='Para la doctrina que distingue la inexistencia de la nulidad, ¿qué efecto tiene esa ratificación?',
  opciones=[
   ('Ninguno: la nada confirmada sigue siendo la nada; no se puede ratificar.',
    'CORRECTO. El acto inexistente no puede ratificarse ni sanearse por el tiempo. Es la nulidad relativa la que se sanea por ratificación (art. 1684).'),
   ('Ninguno: la ratificación solo es posible dentro del primer año desde el contrato.',
    SEMI + 'no hay un plazo para ratificar; el acto inexistente no puede ratificarse nunca, porque no hay nada que confirmar.'),
   ('Lo sanea: toda ineficacia de un acto se corrige por la ratificación posterior.',
    'Incorrecto. Ni la inexistencia ni la nulidad absoluta se sanean por ratificación; solo la nulidad relativa.'),
   ('Lo sanea, pero solo si la ratificación consta en escritura pública.',
    'Incorrecto. La forma de la ratificación no cambia nada: el acto inexistente no puede ratificarse.')],
  correcta='A', articulos='1684',
  objetivo='Evaluar si el alumno sabe que el acto inexistente no puede ratificarse, a diferencia del relativamente nulo.',
  respaldo=['IV.A.3']),

 dict(sub='T20.2',
  caso='Elena y Mauricio, en conjunto, le compraron un terreno a Osvaldo. Elena obtiene en juicio una sentencia que declara la nulidad relativa de la compra, por un vicio que la afectaba solo a ella. Mauricio pretende aprovechar esa sentencia.',
  enunciado='¿Puede Mauricio aprovechar la sentencia, y sería distinto si se hubiera constatado la inexistencia?',
  opciones=[
   ('No puede, pero una inexistencia constatada sí la aprovecharía cualquiera.',
    'CORRECTO. La nulidad declarada a favor de una de varias personas no aprovecha a las otras (art. 1690). Para la doctrina, esta regla no se extiende a la inexistencia.'),
   ('No puede, y tampoco aprovecharía una inexistencia, por la regla del art. 1690.',
    'Incorrecto. Para la doctrina el art. 1690 no puede extenderse a la inexistencia: constatada, cualquier interesado puede aprovecharse de ella.'),
   ('Sí puede, porque una sentencia de nulidad aprovecha a todos los compradores.',
    'Incorrecto. Según el art. 1690, la nulidad declarada a favor de una de ellas no aprovecha a las otras.'),
   ('No puede, porque la nulidad relativa nunca produce efectos frente a terceros.',
    SEMI + 'Mauricio no es un tercero sino otro contratante; no puede aprovecharla por el art. 1690, que la inexistencia no comparte.')],
  correcta='A', articulos='1690',
  objetivo='Evaluar si el alumno distingue el alcance de la declaración de nulidad (art. 1690) del de la inexistencia.',
  respaldo=['IV.A.3']),

 # T20.3 (2)
 dict(sub='T20.3',
  caso='Un abogado debe explicarle a su cliente cómo suelen resolver los tribunales chilenos la discusión sobre si el Código distingue la inexistencia de la nulidad absoluta.',
  enunciado='¿Qué afirmación describe mejor la jurisprudencia?',
  opciones=[
   ('La mayoría de los fallos supremos no la reconoce como sanción autónoma.',
    'CORRECTO. La jurisprudencia ha sido fluctuante, pero la mayoría de los fallos de la Corte Suprema no la reconoce, y cuando la menciona suele aplicarle las reglas de la nulidad absoluta.'),
   ('La Corte Suprema la acepta en forma uniforme desde hace décadas.',
    'Incorrecto. La jurisprudencia ha sido fluctuante, y predomina la tesis que no la reconoce.'),
   ('Los tribunales la reconocen y le aplican la imprescriptibilidad.',
    'Incorrecto. Cuando la reconocen, suele ser en términos retóricos, aplicándole en definitiva las reglas de la nulidad absoluta.'),
   ('La mayoría no la reconoce, porque ninguna doctrina la defiende en Chile.',
    SEMI + 'hay doctrina chilena que la defiende (la que afirma la distinción); el punto es discutido.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno conoce la posición predominante de la jurisprudencia sobre la inexistencia.',
  respaldo=['IV.A.4', 'IV.A.4.4']),

 dict(sub='T20.3',
  caso='Un alumno lee la historia del art. 1683: el proyecto de 1842 decía que la nulidad absoluta no podía sanearse por el tiempo; el texto definitivo dispuso que no se sanea por un lapso que no pase de treinta años, hoy diez.',
  enunciado='¿Qué se concluye de esa historia para la discusión sobre la inexistencia?',
  opciones=[
   ('Que se apartó del modelo francés: la nulidad absoluta se sanea con el tiempo.',
    'CORRECTO. La nulidad absoluta chilena coincide con la inexistencia francesa en sus causales, pero no en sus efectos. Según esta lectura, en Chile son la misma institución y ninguna puede alegarse pasados diez años.'),
   ('Que el codificador siguió de cerca el modelo francés, como dice el Mensaje.',
    'Incorrecto. El Mensaje no es decisivo: la historia del art. 1683 muestra que se apartó conscientemente del modelo francés.'),
   ('Que en Chile la inexistencia es imprescriptible, a diferencia de la nulidad.',
    'Incorrecto. Esa historia apoya lo contrario: ni la inexistencia ni la nulidad absoluta pueden alegarse pasados diez años.'),
   ('Que se apartó del modelo francés, porque el Code no conocía ninguna nulidad.',
    SEMI + 'el Code sí tenía una nulidad, la anulabilidad, equivalente a nuestra relativa; lo que cambió es que la absoluta chilena se sanea.')],
  correcta='A', articulos='1683',
  objetivo='Evaluar si el alumno extrae la conclusión de la historia fidedigna del art. 1683.',
  respaldo=['IV.A.4.3']),

 # T23.1 (2)
 dict(sub='T23.1',
  caso='Se declara por sentencia firme la nulidad de la compraventa de una parcela. Mientras la tuvo, el comprador, que no sabía del vicio, cosechó y vendió dos temporadas de cerezas. La demanda de nulidad se le notificó y la contestó al final de la segunda temporada.',
  enunciado='¿Debe el comprador restituir el valor de las cerezas?',
  opciones=[
   ('No: el poseedor de buena fe no devuelve los frutos que percibió así.',
    'CORRECTO. Es una de las excepciones a las restituciones mutuas: el poseedor de buena fe no devuelve los frutos percibidos mientras estuvo en ese estado, y la buena fe se presume hasta la contestación de la demanda (art. 907).'),
   ('No: los frutos nunca se restituyen cuando se anula un contrato ya cumplido.',
    SEMI + 'los frutos sí se restituyen según las reglas generales; se libera el poseedor de buena fe, por los percibidos mientras lo estuvo.'),
   ('Sí: la nulidad obliga a restituir todo lo recibido, sin excepción.',
    'Incorrecto. La regla de las restituciones tiene excepciones, y una favorece al poseedor de buena fe en cuanto a los frutos.'),
   ('Sí: la buena fe solo importa en la nulidad relativa, no en la absoluta.',
    'Incorrecto. Los efectos de ambas nulidades son iguales; las mismas reglas rigen para las dos.')],
  correcta='A', articulos='907',
  objetivo='Evaluar si el alumno aplica la excepción del poseedor de buena fe en las restituciones de la nulidad.',
  respaldo=['IV.B.4.1', 'IV.B.4.2']),

 dict(sub='T23.1',
  caso='Justino, de 16 años, vendió sin autorización su consola de videojuegos a Lucrecia en $400.000, y con ese dinero pagó la matrícula del preuniversitario que necesitaba para dar la prueba de admisión. Se declara la nulidad relativa de la venta, y Lucrecia pide que le devuelvan los $400.000.',
  enunciado='¿Puede Lucrecia exigir la devolución?',
  opciones=[
   ('Sí: el gasto le era necesario a Justino, y por eso se hizo más rico.',
    'CORRECTO. Quien contrató con un incapaz solo puede exigir lo pagado si prueba que el incapaz se hizo más rico (art. 1688), lo que ocurre si lo gastado le era necesario o si conserva lo adquirido.'),
   ('Sí: en la nulidad cada parte siempre restituye lo que recibió.',
    SEMI + 'cuando la nulidad es por incapacidad rige el art. 1688; aquí procede porque el gasto era necesario.'),
   ('No: al incapaz nunca se le puede exigir la devolución del precio.',
    'Incorrecto. Se le puede exigir si se hizo más rico, como cuando lo gastado le era necesario.'),
   ('No: la protección del art. 1688 se aplica a cualquier causal de nulidad.',
    'Incorrecto. La protección es exclusiva de la incapacidad, y aun en ella cede si el incapaz se enriqueció.')],
  correcta='A', articulos='1688',
  objetivo='Evaluar si el alumno aplica el art. 1688 cuando el incapaz se hizo más rico por un gasto necesario.',
  respaldo=['IV.B.4.2']),

 # T23.2 (2). En negativo.
 dict(sub='T23.2',
  caso='Declarada una nulidad o privado de efectos un título, el dueño original intenta recuperar la cosa de manos de un tercero de buena fe en cuatro situaciones distintas.',
  enunciado='¿En cuál de ellas SÍ procede la acción reivindicatoria contra el tercero?',
  opciones=[
   ('Se anuló una venta por dolo, y el tercero compró la cosa hace solo un año.',
    'CORRECTO. La nulidad, absoluta o relativa, da acción reivindicatoria contra terceros, sin importar su buena fe (art. 1689). Un año no basta para que haya ganado el dominio por prescripción.'),
   ('Se rescindió una venta por lesión enorme y el comprador ya la vendió.',
    'Incorrecto. En la lesión enorme, si el comprador ya enajenó la cosa, la propia acción de rescisión se pierde (art. 1893).'),
   ('El heredero declarado indigno ya había vendido el bien heredado.',
    'Incorrecto. Lo enajenado por el indigno solo se persigue en manos de terceros de mala fe (art. 974).'),
   ('Se anuló la venta, pero el tercero ya ganó el dominio por prescripción.',
    'Incorrecto. Cuando el tercero ganó el dominio por prescripción no hay reivindicación posible (art. 2517).')],
  correcta='A', articulos='974, 1689, 1893, 2517',
  objetivo='Evaluar si el alumno distingue la regla de la reivindicación contra terceros de sus excepciones (pregunta en el sentido de cuál procede).',
  respaldo=['IV.B.4.3', 'IV.B.4.4']),

 dict(sub='T23.2',
  caso='Quien vendió un departamento por un contrato que sabe nulo quiere recuperarlo; el comprador ya se lo vendió a un tercero. Su abogado le pregunta qué acciones debe entablar y si debe hacerlo en uno o en dos juicios.',
  enunciado='¿Qué es lo correcto?',
  opciones=[
   ('La de nulidad, personal, y la reivindicatoria, real, en un mismo juicio.',
    'CORRECTO. Por lógica se gana primero la nulidad, pero el Código de Procedimiento Civil permite demandar ambas juntas, sujetando la reivindicatoria a que se acoja la de nulidad.'),
   ('Las dos, en un mismo juicio, porque ambas son acciones reales contra el tercero.',
    SEMI + 'la acción de nulidad es personal y la reivindicatoria es real; lo que permite acumularlas es la ley procesal, no su naturaleza.'),
   ('Solo la de nulidad: la sentencia le devuelve el departamento automáticamente.',
    'Incorrecto. Contra el tercero poseedor hay que entablar la reivindicatoria (art. 1689).'),
   ('Las dos, pero en juicios sucesivos: primero la nulidad y después la otra.',
    'Incorrecto. Aunque ese sería el orden lógico, la ley procesal permite demandarlas juntas en el mismo juicio.')],
  correcta='A', articulos='1689',
  objetivo='Evaluar si el alumno conoce las acciones que nacen de la nulidad, su naturaleza y su acumulación.',
  respaldo=['IV.B.4.4']),

 # T23.3 (2)
 dict(sub='T23.3',
  caso='Dos personas celebran un contrato de compraventa de una casa por instrumento privado, sin escritura pública. Luego discuten si, aunque no valga como compraventa, el documento podría valer al menos como promesa de compraventa.',
  enunciado='¿Puede operar aquí la conversión del acto nulo?',
  opciones=[
   ('No: la escritura es solemnidad, y no hay instrumento privado que valga.',
    'CORRECTO. Es un límite de la conversión (art. 1701): cuando la ley exige el instrumento público como solemnidad, el acto no vale ni como compraventa ni como promesa. La Corte Suprema ha dicho que las hipótesis de conversión son de aplicación estricta.'),
   ('No: la conversión solo opera entre contratos de la misma naturaleza.',
    SEMI + 'la conversión material supone precisamente un negocio de distinta naturaleza; aquí no opera por la solemnidad del art. 1701.'),
   ('Sí: es una conversión formal, porque la promesa solo exige un escrito.',
    'Incorrecto. La conversión formal supone que las partes usaron una forma más exigente que la que pedía la ley; aquí faltó la forma exigida.'),
   ('Sí: es una conversión material, porque las partes la habrían querido.',
    'Incorrecto. Aunque esa haya sido su voluntad hipotética, la solemnidad del art. 1701 impide la conversión.')],
  correcta='A', articulos='1701',
  objetivo='Evaluar si el alumno aplica el límite de la conversión cuando el instrumento público es solemnidad.',
  respaldo=['IV.B.4.5']),

 dict(sub='T23.3',
  caso='Una ley dispone que cierto acto que las partes celebran como irrevocable valdrá siempre como revocable, aunque ellas hayan querido otra cosa.',
  enunciado='¿Qué clase de conversión hay?',
  opciones=[
   ('Legal: el acto toma, por mandato de la ley, los efectos de otro negocio.',
    'CORRECTO. En la conversión legal el acto nulo pasa a tener, por mandato de la ley, los efectos de otro negocio, como la donación irrevocable entre cónyuges, que la ley entiende revocable. Por ser imperativa, las partes solo pueden dejarlo sin efecto de común acuerdo.'),
   ('Legal: depende de la voluntad hipotética de las partes, que la ley presume.',
    SEMI + 'la voluntad hipotética es el requisito de la conversión material; la legal opera por mandato de la ley.'),
   ('Formal: solo cambia la documentación del acto, no el negocio mismo.',
    'Incorrecto. En la formal no cambia nada del negocio; aquí cambian sus efectos.'),
   ('Material: cumple los requisitos de otro negocio y las partes lo querrían.',
    'Incorrecto. Aquí el cambio lo impone la ley, aunque las partes hayan querido otra cosa.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno identifica la conversión legal y la distingue de la formal y la material.',
  respaldo=['IV.B.4.5']),

 # T24.1 (2)
 dict(sub='T24.1',
  caso='Al firmar un arriendo, el arrendador piensa en secreto que no quiere arrendar y que, si le conviene, dirá después que fue "de mentira". El arrendatario no sabe nada.',
  enunciado='¿Cómo se califica la situación?',
  opciones=[
   ('Reserva mental: el acto vale en principio, porque el otro ignoraba todo.',
    'CORRECTO. En la reserva mental el declarante guarda su voluntad en secreto, sin que el destinatario lo sepa ni lo consienta. Por eso el acto es en principio válido.'),
   ('Reserva mental: un arriendo es un acto unilateral, que no admite simulación.',
    SEMI + 'el arriendo es bilateral y podría simularse; aquí no hay simulación porque falta el acuerdo del arrendatario.'),
   ('Simulación: lo declarado no coincide con lo querido, y el acto es nulo.',
    'Incorrecto. La simulación exige el acuerdo de quien recibe la declaración, que aquí falta.'),
   ('Simulación lícita: no busca perjudicar a terceros, y vale lo que se quería.',
    'Incorrecto. No hay simulación sin concierto con la otra parte; y en la reserva mental vale lo declarado.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno distingue la reserva mental de la simulación y su efecto.',
  respaldo=['IV.D.1']),

 dict(sub='T24.1',
  caso='Un estudiante busca en el Código Civil chileno el título que regula la simulación y no lo encuentra.',
  enunciado='¿Cuál es la explicación correcta?',
  opciones=[
   ('No existe: la institución se construyó sobre todo con el art. 1707.',
    'CORRECTO. El Código no regula la simulación ni usa esa palabra; doctrina y jurisprudencia coinciden en que la ilícita es contraria a derecho y la construyeron sobre el art. 1707.'),
   ('No existe, porque en Chile simular es siempre lícito para las partes.',
    SEMI + 'que el Código no la regule no la vuelve lícita: la simulación ilícita es contraria a derecho para doctrina y jurisprudencia.'),
   ('Está en el título de la nulidad, que la menciona como causal expresa.',
    'Incorrecto. El Código no usa la palabra simulación en ninguna disposición.'),
   ('Está en el Código de Comercio, que regula todos los contratos simulados.',
    'Incorrecto. La relevancia de la simulación fuera del Código Civil está en el derecho penal y el tributario, no en una regulación general mercantil.')],
  correcta='A', articulos='1707',
  objetivo='Evaluar si el alumno sabe que el Código no regula la simulación y que se construyó sobre el art. 1707.',
  respaldo=['IV.D.2']),

 # T24.2 (2)
 dict(sub='T24.2',
  caso='Por un motivo inocente, las partes de una venta declararon en la escritura pública un precio de $40.000.000, y en un documento privado acordaron que el real era $30.000.000. Un tercero que no sabía nada adquiere derechos confiando en la escritura pública.',
  enunciado='¿Qué precio rige entre las partes y cuál puede invocar el tercero?',
  opciones=[
   ('Entre las partes, $30 millones; el tercero puede invocar la escritura pública.',
    'CORRECTO. Entre las partes rige la voluntad real; frente al tercero de buena fe, el art. 1707 vuelve inoponible el documento privado, y puede invocar el acto público.'),
   ('Entre las partes, $30 millones; el tercero está atado a lo que ellas acordaron.',
    'Incorrecto. El art. 1707 le vuelve inoponible el documento privado al tercero de buena fe.'),
   ('Para todos rige la escritura pública, porque prima sobre el documento privado.',
    'Incorrecto. Entre las partes, que conocen la verdad, rige lo pactado en el documento privado.'),
   ('Entre las partes, $30 millones; y el tercero, la pública porque toda simulación es ilícita.',
    SEMI + 'la simulación no es siempre ilícita; el tercero invoca la pública porque el art. 1707 le hace inoponible el documento privado.')],
  correcta='A', articulos='1707',
  objetivo='Evaluar si el alumno aplica los efectos de la simulación lícita entre las partes y frente al tercero de buena fe.',
  respaldo=['IV.D.3']),

 dict(sub='T24.2',
  caso='En una compraventa, el precio escrito en el contrato no coincide con el que las partes acordaron. Ninguna de las dos se dio cuenta: fue un error de transcripción.',
  enunciado='¿Hay simulación?',
  opciones=[
   ('No: falta la conciencia de la disconformidad; hay un simple error.',
    'CORRECTO. La simulación ilícita exige disconformidad, deliberación y conciencia de ella, concierto entre las partes e intención de engañar a terceros. Sin conciencia, hay error.'),
   ('No: para simular, el precio declarado debe ser mayor que el real.',
    SEMI + 'no importa hacia dónde vaya la diferencia; lo que falta aquí es la conciencia de la disconformidad.'),
   ('Sí: hay disconformidad entre la voluntad real y la declarada.',
    'Incorrecto. La disconformidad es solo el primer requisito; faltan la conciencia, el concierto y la intención de engañar.'),
   ('Sí, pero lícita: no hubo intención de engañar a ningún tercero.',
    'Incorrecto. Sin conciencia ni concierto no hay simulación alguna, ni lícita ni ilícita.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno distingue la simulación del error por la conciencia de la disconformidad.',
  respaldo=['IV.D.4.1']),

 # T24.3 (2)
 dict(sub='T24.3',
  caso='Una persona quiere regalarle un departamento a su sobrino, pero firman con él una compraventa con un precio que nunca se paga ni se pretende pagar.',
  enunciado='¿Qué clase de simulación hay?',
  opciones=[
   ('Relativa: se aparenta una venta, pero las partes quieren una donación.',
    'CORRECTO. En la simulación relativa coexisten el acto ostensible (la compraventa) y el disimulado (la donación); aquí la diferencia está en la naturaleza del acto.'),
   ('Relativa: hay interposición de persona; el sobrino es un prestanombre.',
    SEMI + 'el sobrino es el verdadero adquirente, no un prestanombre; la diferencia está en la naturaleza del acto, no en los sujetos.'),
   ('Absoluta: el precio nunca se pagó, así que no se celebró ningún acto.',
    'Incorrecto. Sí se quiso un acto, la donación: en la absoluta no se quiere ninguno.'),
   ('Absoluta: toda simulación entre parientes cercanos es absoluta.',
    'Incorrecto. La clase no depende del parentesco, sino de si las partes quieren algún acto distinto del declarado.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno identifica una simulación relativa en la naturaleza del acto.',
  respaldo=['IV.D.4.2']),

 dict(sub='T24.3',
  caso='Declarada una simulación relativa, se discute qué pasa con el acto disimulado que las partes realmente querían.',
  enunciado='¿Qué suerte corre el acto disimulado?',
  opciones=[
   ('Vale si cumple sus propios requisitos de existencia y de validez.',
    'CORRECTO. El acto simulado queda sin efecto; el disimulado produce sus efectos con normalidad si cumple sus propios requisitos, y es nulo si no los cumple.'),
   ('Vale si cumple sus requisitos, pues lo oculto nunca es ilícito.',
    SEMI + 'el acto oculto puede ser ilícito o no cumplir sus requisitos, y entonces es nulo.'),
   ('Es siempre nulo, porque nació oculto en una contradeclaración.',
    'Incorrecto. Estar oculto no lo invalida: depende de que cumpla sus propios requisitos.'),
   ('Queda inexistente, igual que el aparente en la simulación absoluta.',
    'Incorrecto. El acto disimulado sí fue querido por las partes y vale si cumple sus requisitos.')],
  correcta='A', articulos='',
  objetivo='Evaluar si el alumno conoce la suerte del acto disimulado en la simulación relativa.',
  respaldo=['IV.D.4.2']),

 # T24.4 (2)
 dict(sub='T24.4',
  caso='Un acreedor demanda la simulación de una hipoteca que su deudor constituyó a favor de un amigo, por un préstamo que nunca existió, y ofrece declaraciones de testigos. El monto supera con creces las dos unidades tributarias.',
  enunciado='¿Puede el acreedor probar la simulación con testigos?',
  opciones=[
   ('Sí: los terceros prueban la simulación misma, no la obligación.',
    'CORRECTO. A los terceros se les permite cualquier medio, incluida la prueba de testigos aunque la obligación supere las dos unidades tributarias (art. 1709 inc. 1°). Entre las partes, en cambio, está vedada.'),
   ('Sí: en materia de simulación la prueba de testigos es libre para todos.',
    SEMI + 'entre las partes la prueba de testigos está vedada (art. 1709 inc. 2°); la libertad es de los terceros.'),
   ('No: el art. 1709 impide probar con testigos obligaciones de ese monto.',
    'Incorrecto. Esa limitación no alcanza al tercero que prueba la simulación, porque no prueba la obligación.'),
   ('No: la simulación solo puede probarse con la contraescritura.',
    'Incorrecto. La simulación casi nunca se prueba directamente; las presunciones son decisivas.')],
  correcta='A', articulos='1709',
  objetivo='Evaluar si el alumno sabe que los terceros pueden probar la simulación con testigos.',
  respaldo=['IV.D.4.4']),

 dict(sub='T24.4',
  caso='Durante la liquidación de su sociedad conyugal (el régimen de bienes del matrimonio que se reparte al terminar), se descubre que el marido simuló vender a un amigo un auto de la sociedad para que su cónyuge no lo contara entre los bienes a repartir.',
  enunciado='¿Qué sanción se le ha aplicado en la práctica a una conducta así?',
  opciones=[
   ('La del art. 1768: pierde su porción en el auto y debe restituirlo doblado.',
    'CORRECTO. Si el legislador fijó una sanción especial, rige esa (art. 10). El art. 1768 sanciona al cónyuge que oculta o distrae dolosamente una cosa de la sociedad conyugal, y se ha aplicado a estas compraventas simuladas.'),
   ('Solo la nulidad absoluta del acto simulado, porque es la única sanción civil.',
    'Incorrecto. La nulidad absoluta es la regla, pero si la ley fija una sanción especial rige esa (art. 10).'),
   ('La del art. 1768, porque toda simulación entre cónyuges se sanciona así.',
    SEMI + 'el art. 1768 sanciona al cónyuge que oculta o distrae dolosamente bienes sociales, no cualquier simulación entre cónyuges.'),
   ('Ninguna: la simulación entre cónyuges es siempre una simulación lícita.',
    'Incorrecto. Busca perjudicar al otro cónyuge: es ilícita.')],
  correcta='A', articulos='10, 1768',
  objetivo='Evaluar si el alumno identifica la sanción especial del art. 1768 para la simulación del cónyuge.',
  respaldo=['IV.D.4.3']),
]

# Las tres opciones no correctas se redactaron en el orden [semi correcta, incorrecta, incorrecta]
# (salvo en las tres en negativo, que no llevan semi, y en dos ítems en que la semi va al final):
# se rotan según el número del ítem, para que la semi correcta no quede siempre en la misma letra.
for _n, _it in enumerate(ITEMS):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _k = (_n * 2) % 3
    _ops = _ops[_k:] + _ops[:_k]
    _ops.insert(_i, _ok)
    _it['opciones'] = _ops

POSICION = 'BDACCADBDABCACBDBCADDABCADB'
assert len(POSICION) == len(ITEMS)
for _it, _destino in zip(ITEMS, POSICION):
    _i = 'ABCD'.index(_it['correcta'])
    _ops = list(_it['opciones'])
    _ok = _ops.pop(_i)
    _ops.insert('ABCD'.index(_destino), _ok)
    _it['opciones'], _it['correcta'] = _ops, _destino

INFORME = dict(
 titulo='Discriminación MC · Tanda 10: Efectos del acto, inexistencia, efectos de la nulidad y simulación',
 puntos=[
  ('Generalidades de los efectos (III.1)', 'Evicción como efecto natural.'),
  ('Partes y terceros (III.2)', 'Tercero absoluto (en negativo); partes con representante, testigos y notaria.'),
  ('Efecto relativo y excepciones (III.3.1-3.2)', 'Estipulación a favor de la nieta; novación y codeudor solidario.'),
  ('Efecto absoluto (III.3.3)', 'Interferencia con dolo; tercero que invoca el contrato.'),
  ('Concepto y origen de la inexistencia (IV.A.1-2)', 'Rasgos según sus defensores (en negativo); origen.'),
  ('Diferencias con la nulidad (IV.A.3)', 'Ratificación; art. 1690.'),
  ('¿Distingue el Código la inexistencia? (IV.A.4)', 'Jurisprudencia; historia del art. 1683.'),
  ('Efectos entre las partes (IV.B.4.1-2)', 'Frutos del poseedor de buena fe; gasto necesario del incapaz.'),
  ('Efectos respecto de terceros (IV.B.4.3-4)', 'Cuándo sí procede la reivindicación; acciones y su acumulación.'),
  ('Conversión (IV.B.4.5)', 'Límite de la solemnidad; conversión legal.'),
  ('Concepto de simulación (IV.D.1-2)', 'Reserva mental; art. 1707.'),
  ('Simulación lícita e ilícita (IV.D.3-4.1)', 'Precio en la contraescritura; error de transcripción.'),
  ('Absoluta y relativa (IV.D.4.2)', 'Donación disimulada; suerte del acto disimulado.'),
  ('Sanción, prueba y acción (IV.D.4.3-4.5)', 'Testigos del tercero; art. 1768.'),
 ],
 cobertura=[],
 revisar=[],
 avisos=[],
 redundancia='',
)
INFORME['cobertura'] = [(it['objetivo'].replace('Evaluar si el alumno ', '').rstrip('.'), it['sub']) for it in ITEMS]

from informe_tanda10 import AVISOS as _AV, REDUNDANCIA as _RE, REVISAR as _RV  # noqa: E402
INFORME['avisos'] = _AV
INFORME['redundancia'] = _RE
INFORME['revisar'] = _RV['lote_mc11']
