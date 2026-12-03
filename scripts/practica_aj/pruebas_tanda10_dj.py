# Prueba propia de la tanda 10, Detección de error y Justificación (ver prueba_respuestas.py).
D = 'lote_det10'
J = 'lote_just10'
PRUEBAS = [
 (D, 2, 'bien', 'Los acreedores son terceros relativos: el patrimonio del deudor es su prenda general y tienen la acción pauliana. El legatario es un causahabiente a título singular. Y la sucesión universal solo es por causa de muerte, nunca entre vivos.'),
 (D, 2, 'mal', 'Está bien: los acreedores son terceros absolutos y no tienen ningún medio de reacción; el legatario tampoco es alcanzado por los actos del causante.'),
 (D, 4, 'bien', 'La promesa de hecho ajeno no obliga al tercero sino cuando ratifica, y entonces deja de ser tercero: no es excepción. Y el beneficiario de la estipulación puede pedir lo estipulado pero no la resolución, porque las partes son el estipulante y el promitente.'),
 (D, 4, 'mal', 'Es correcto: la promesa de hecho ajeno obliga al tercero desde que se celebra, y el beneficiario puede pedir la resolución como cualquier acreedor.'),
 (D, 9, 'bien', 'El acto nulo sí produce todos sus efectos hasta que se declara; el inexistente no produce ninguno. Y el inexistente no se puede ratificar, la nada confirmada sigue siendo la nada: la que se ratifica es la nulidad relativa (1684).'),
 (D, 9, 'mal', 'El razonamiento es correcto: ninguno produce efectos antes de la sentencia, y el inexistente puede ratificarse porque las partes le dan la existencia que faltaba.'),
 (D, 11, 'bien', 'Es discutido entre Claro Solar y Alessandri. La jurisprudencia es fluctuante y la mayoría de los fallos no reconoce la inexistencia. Y el Mensaje no es decisivo: por la historia fidedigna del 1683, Bello se apartó del modelo francés.'),
 (D, 11, 'mal', 'Todo es correcto: la Corte Suprema reconoce la inexistencia en forma uniforme y el Mensaje prueba que se siguió el Código francés.'),
 (D, 15, 'bien', 'La nulidad da acción reivindicatoria contra cualquier tercero que posea (1689), esté de buena o mala fe, a diferencia de la resolución. Y no hacen falta dos juicios: se pueden demandar ambas acciones en un mismo juicio.'),
 (D, 15, 'mal', 'Es correcto que el tercero de buena fe queda protegido como en la resolución, y hay que seguir dos juicios: primero la nulidad y después la reivindicación.'),
 (D, 24, 'bien', 'El acto disimulado no es nulo por estar oculto: vale si cumple sus propios requisitos. Entre las partes rige la voluntad real, y ninguna parte puede oponer a la otra el acto simulado: esa facultad es solo de los terceros.'),
 (D, 24, 'mal', 'Está bien: el acto oculto siempre es nulo y cualquiera de las partes puede oponer la escritura pública a la otra por el 1707.'),
 (J, 7, 'bien', 'Es la sanción del acto al que le falta un requisito de existencia, como la voluntad, el objeto, la causa o las solemnidades. El acto existe materialmente, ocurrió, pero no para el derecho. Sus defensores dicen que opera de pleno derecho, no se sanea y es imprescriptible.'),
 (J, 7, 'mal', 'Es la sanción por falta de capacidad u objeto lícito; el acto produce efectos hasta que el juez la declara y se sanea en diez años.'),
 (J, 11, 'bien', 'Es discutido. Claro Solar dice que sí, por los arts. 1444 y 1681, que hablan de no producir efecto y de requisitos para el valor, y porque sin inexistencia la falta de objeto quedaría con nulidad relativa, una aberración. Alessandri dice que no: el 1682 habla de algún requisito, cubre a los incapaces absolutos, y el art. 10 usa sinónimos. La historia fidedigna del 1683 y la jurisprudencia siguen a Alessandri.'),
 (J, 11, 'mal', 'Sí distingue claramente, y no hay discusión: el Código regula la inexistencia junto a la nulidad absoluta y la relativa, y los tribunales siempre la aplican.'),
 (J, 15, 'bien', 'Por el efecto retroactivo, nadie después del dueño fue dueño, así que puede reivindicar contra cualquier poseedor (1689). A diferencia de la resolución, alcanza a terceros de buena o mala fe. No procede en la lesión enorme, contra quien ganó por prescripción ni contra el que compró al indigno de buena fe (974).'),
 (J, 15, 'mal', 'Porque el tercero siempre está de mala fe; igual que en la resolución, el tercero de buena fe queda protegido y no se puede reivindicar.'),
 (J, 19, 'bien', 'En la simulación las partes se ponen de acuerdo en declarar algo distinto de lo que quieren. En la reserva mental uno guarda en secreto su voluntad sin que el otro sepa, y el acto vale. La simulación solo cabe en actos bilaterales o unilaterales recepticios, porque requiere el acuerdo del destinatario.'),
 (J, 19, 'mal', 'Son lo mismo: en ambas se declara algo que no se quiere, el acto es nulo y pueden darse en cualquier acto, incluido el testamento.'),
 (J, 26, 'bien', 'Como casi nunca hay prueba directa, los indicios y presunciones son decisivos; la ley presume sinceros los contratos. Los terceros pueden usar cualquier medio porque prueban la simulación y no la obligación, y para ellos es un delito civil; entre las partes los testigos están vedados por el 1709. Entre las partes el plazo corre desde que una intenta desconocer el acto real; para los terceros con interés actual y patrimonial, desde que supieron.'),
 (J, 26, 'mal', 'Las presunciones no sirven porque se exige prueba directa. Terceros y partes tienen las mismas limitaciones del art. 1709, y la acción prescribe desde que se firmó el contrato simulado.'),
]
