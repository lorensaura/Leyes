# Preguntas de Acto Jurídico (módulo de Práctica)

> Estado vivo del contenido de Práctica de Acto Jurídico: Evaluación,
> Alternativas, Flashcards y Memorice de definiciones. Se actualiza **in
> place** (no se agrega una entrada nueva por sesión). Si Laura dice
> "retoma las preguntas de Acto Jurídico", leer este archivo primero y
> resumir en pocas líneas dónde quedó.
> Fuente única del contenido: `04_Acto_Juridico_Manual.html` (manual
> actualizado, terminado el 2026-10-07, capítulos I a VI).

## Estado por capítulo

**Dónde quedó (al 2026-12-03). Publicadas Nulidad, Error y las tandas 4,
5 y 6 (595 preguntas de Evaluación de AJ en la app, 2026-12-02).
Las tandas 7, 8, 9 y 10 esperan la revisión de Laura (la 9 y la 10,
cargadas el 2026-12-03), con los criterios de sus revisiones ya aplicados.
Lo último está commiteado en la rama `worktree-aj-ejemplos-error`, por
fusionar a `main` con GitHub Desktop. Sigue la tanda 11 (inoponibilidad,
otras causales de ineficacia y representación), y decidir Alternativas y
Memorice.
**Cómo manda Laura sus revisiones:** pegadas en el chat, una línea por id
con su comentario (lo que menos tokens gasta; Airtable es lo más caro).
Si es muy larga, un archivo en `DERECHO LIBRE/Documentos de trabajo/`. El contenido vive en Airtable,
así que no depende del repo:**
- **Flashcards:** 291, revisadas contra el manual y **publicadas** (2026-10-09).
- **Evaluación:** en curso, tema por tema (orden de relevancia) y tipo por
  tipo. **Nulidad · Aplicación completa: 30 preguntas**, sin publicar
  (tanda 1, 17, y tanda 2, 13, **ambas aprobadas por Laura**; se
  publican junto con el resto de Nulidad). **Nulidad · Detección de error
  completa: 30 preguntas** (tanda 1, 17, y tanda 2, 13), **aprobadas**.
  **Nulidad · Justificación completa: 27 preguntas** (tanda 1, 17, y
  tanda 2, 10), **aprobadas** (la tanda 2, con sus cambios, el
  2026-11-27). **Nulidad · Discriminación MC: 31 preguntas** (tanda 1, 16, y
  tanda 2, 9, **aprobadas por Laura el 2026-11-28** con sus cambios;
  tanda 3, 6, aprobada sin cambios). **Nulidad completa (118 preguntas de
  los 4 tipos) publicada el 2026-11-28**: `publicado` y `Verificado` en
  Airtable, y sincronizada a Supabase (118 filas `acto_juridico` en
  `evaluacion_practica`, comprobado).
  **Tanda 3, Error (119): revisada por Laura el 2026-11-29, corregida con
  sus comentarios y publicada el 2026-12-01** (`publicado` y `Verificado`
  en la base I-III, sincronizada: Supabase tiene 237 filas `acto_juridico`
  publicadas, 118 de Nulidad y 119 de Error). **Tanda 4, Causa, vicios en
  general, ineficacia en general y ratificación (108, tras eliminar
  `aj-just-068`, `073` y `aj-aplic-070`)**: revisada por Laura, corregida y
  **publicada el 2026-12-01** (sincronizada: Supabase tiene 345 filas
  `acto_juridico`). **Tanda 5, Objeto
  y objeto ilícito (127, tras eliminar `aj-det-123`)**: los cuatro tipos
  revisados por Laura, corregidos y **publicados el 2026-12-01** (detalle en
  "Siguiente paso exacto").
  **Tanda 6, Dolo, fuerza y lesión (123, tras eliminar `aj-det-148`)**: revisada por Laura,
  corregida y **publicada el 2026-12-02** (sincronizada: Supabase tiene 595 filas `acto_juridico`).
  **Tanda 7, Cap. I sin clasificaciones y modalidades (114 nuevas + 6 del
  borrador reescritas)**: cargada el 2026-11-29, sin publicar, esperando la
  revisión de Laura.
  **Tanda 8, Clasificaciones y fraude a la ley (82 nuevas + 6 del borrador
  reescritas)**: cargada el 2026-11-29, sin publicar, esperando la revisión
  de Laura.
  **Tanda 9, Voluntad, formación del consentimiento, capacidad y
  formalidades (124)**: cargada el 2026-12-03, sin publicar, esperando la
  revisión de Laura.
  **Tanda 10, Efectos del acto, inexistencia, efectos de la nulidad y
  simulación (108)**: cargada el 2026-12-03, sin publicar, esperando la
  revisión de Laura.
- **Conexiones con otras materias:** 61, en Airtable (tabla Conexiones).
- **Alternativas y Memorice de definiciones:** pendientes (ver "Por acordar").
- **Infraestructura nueva (2026-10-09 y 10):** corrección flexible en la
  app con botón "Lo dije con otras palabras" y registro para revisión por
  IA; un solo prompt de creación (`docs/prompts-practica/`); Evaluación de
  AJ en dos bases aparte de Airtable por capítulo.

| Capítulo del manual | Estado |
|---|---|
| I. Teoría general del acto jurídico | **Flashcards: todos los subtemas cubiertos** (lote 2). **Evaluación: temas 1 a 4 cargados en la tanda 7 y clasificaciones (tema 5) en la tanda 8** (sin publicar). Alternativas: lote 1 en borrador |
| II. Requisitos (A voluntad, B capacidad, C objeto, D causa, E formalidades) | **Capítulo completo (temas 6 a 16): Flashcards de todos los subtemas cubiertas** (lotes 2 a 5) |
| III. Efectos | **Flashcards de todos los subtemas cubiertas** (lote 5) |
| IV. Ineficacia (A inexistencia, B nulidad, C lesión, D simulación, E inoponibilidad, F fraude a la ley, G otras) | **Capítulo completo (temas 18 a 27): Flashcards de todos los subtemas cubiertas** (lotes 6 a 9). **Evaluación: Nulidad (tema 20) · Aplicación completa, 30 aprobadas** (tandas 1 y 2), **Detección de error completa, 30 aprobadas** (tandas 1 y 2) **Justificación completa, 27 aprobadas** (tandas 1 y 2) y **Discriminación MC completa, 31**; **las 118 publicadas el 2026-11-28**. Fraude a la ley (tema 26) en la tanda 8, sin publicar |
| V. Representación | **Flashcards de todos los subtemas cubiertas** (lote 10, con pocas tarjetas) |
| VI. Modalidades | **Flashcards de todos los subtemas cubiertas** (lote 10, con pocas tarjetas) |

Además existen, de antes y también en Revisar, 10 ítems del Cap. I
cargados el 2026-09-28 (`aj-aplic-001`, `aj-det-001`, `aj-just-001`,
`aj-mc-001`, `aj-fc-001` a `006`). Se revisaron contra el manual
actualizado el 2026-10-07 y siguen correctos.

Memorice de **artículos** de AJ ya existe desde 2026-08-12 (40 artículos,
publicados, ver `docs/camino-a-beta.md`). Lo nuevo es Memorice de
**definiciones**.

## Relevancia de los temas según exámenes de grado reales

Análisis del 2026-10-07 sobre la carpeta `Apuntes/CIVIL/PREGUNTAS` (que
Laura armó con preguntas de exámenes de grado), para decidir qué temas
necesitan más preguntas en Digesto.

**Qué se contó.** La unidad es el **examen**: en cuántos exámenes
distintos apareció cada tema (si un examinador hizo diez preguntas
seguidas sobre nulidad, cuenta como un examen con nulidad, no como diez).
Se usaron tres fuentes de exámenes reales, **81 exámenes en total**:
- `Preguntas Grado ACA.numbers`, hoja **Civil**: 28 exámenes de 2018-2019
  con fecha y examinador (Correa, Sochting, Jiménez, Cruz, Boetsch, Lyon,
  Verdugo, Cifuentes y otros), filas marcadas "T. Ley y T. AJ".
- Misma planilla, hoja **LYON**: 48 cédulas o listas, filas marcadas
  "T. Ley y T. AJ".
- `PREGUNTAS ACTO JURIDICO.pages`: 5 interrogatorios orales completos
  (bloques UNO a SEIS).

En total, 1.162 preguntas de Acto Jurídico. Se apartaron 76 preguntas de
Teoría de la Ley (otra materia) y quedaron 94 sin tema reconocible (por
ejemplo, la teoría de los actos propios, que no está en el manual).

**Qué no se contó, y por qué.** `PREGUNTAS CIVIL - EXAMENES COMPLETOS`
y el listado suelto del final de `PREGUNTAS ACTO JURIDICO` mezclan
Obligaciones, Personas y Familia sin separación clara, y meterlos
ensuciaba el conteo. `Preguntas AJ.pages` (y sus copias `.docx`) es el
banco de preguntas ya redactado, no un registro de exámenes: es material
útil para escribir, pero no mide frecuencia. Los demás archivos (Bienes,
Contratos, Matrimonio, Responsabilidad y las planillas de Procesal) son
de otras materias.

**Cómo se clasificó.** Cada pregunta se asignó a uno de 29 temas que
siguen el índice del manual, por palabras clave. Una pregunta de
seguimiento sin palabras clave (por ejemplo, "¿y quién puede pedirla?")
hereda el tema de la anterior del mismo examen; la herencia suma
preguntas, pero no cuenta un examen nuevo. Se revisaron muestras al azar
y se corrigieron los errores encontrados, pero la clasificación es
automática: los números son una buena aproximación del peso relativo, no
un conteo exacto. Dentro de cada tema, la pregunta se asignó además a
uno de sus subtemas con el mismo método; las preguntas generales del tema
("hablemos de la nulidad") cuentan para el tema, pero no para ningún
subtema.

**Ojo con los temas que el examen pregunta en otras materias.** Algunos
temas del manual se preguntan mucho, pero el examinador los anota en otra
materia: la representación y el mandato en Fuentes, las modalidades en
Obligaciones, la capacidad en Personas (174, 61 y 43 preguntas en esas
materias, respectivamente). El informe lo muestra bajo el nombre de cada
tema, para no subestimarlos; la cifra también está en el catálogo
(`otras_materias`).

**Niveles:** Alta = aparece en el 25% o más de los exámenes; Media = 10%
a 24%; Baja = menos de 10%.

La tabla con la relevancia de cada tema y subtema está en el tablero de
abajo (filas en negrita = tema; filas sangradas = subtemas).

## Tablero de cobertura por tema y subtema

Los 29 temas (filas en negrita, en el orden del manual) se dividen en 132
subtemas que siguen el índice del manual. Los subtemas viven **dentro**
de su tema: en Airtable, cada pregunta se liga a uno de los 29 temas
(tabla Temas) y lleva el nombre exacto de su subtema en el campo
`subtema`. El tablero separa los subtemas para ver qué falta preguntar
en cada uno. El catálogo de temas y subtemas, con la relevancia de cada
uno y el mapa de Memorice y de los recuadros "No confundir", está en
`scripts/aj_temas_subtemas.json`.

**Para actualizarlo después de cada lote:** `python3
scripts/tablero_cobertura_aj.py`. Cuenta en vivo desde Airtable y
Supabase (y suma las Alternativas en SQL que todavía no se corren),
reescribe la tabla de abajo y el informe
`DERECHO LIBRE/Informes/Informe_AJ_relevancia_temas.html`. Por eso, toda
pregunta nueva debe llevar en `subtema` el nombre **exacto** de un
subtema del catálogo; si no, el script la avisa como "sin subtema" y no
la cuenta.

<!-- tablero:inicio -->
*Generado por `scripts/tablero_cobertura_aj.py`. No editar a mano: correr el script de nuevo.*

| Tema / subtema | Sección | Relevancia | Exámenes (de 81) | Aplicación | Detección de error | Justificación | Discr. MC | Alternativas | Flashcards | Recuadros No confundir (ya incluidos en Flashcards) | Memorice |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **1. Concepto de acto jurídico; hechos jurídicos** | I.1-4 | **Baja** | **3 (4%)** | **5** | **5** | **5** | **5** | **3** | **7** | **1** | **1** |
| &nbsp;&nbsp;&nbsp;La teoría del acto jurídico en el Código Civil | I.1-2 | | · | 1 | 1 | 1 | 1 | 1 | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Hechos jurídicos: concepto y clasificación | I.3 | | · | 1 | 1 | 1 | 1 | 1 | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Acto jurídico y negocio jurídico | I.3 (No confundir) | | · | 1 | 1 | 1 | 1 | · | 1 | 1 | · |
| &nbsp;&nbsp;&nbsp;Concepto de acto jurídico y sus elementos | I.4 | | 2 | 2 | 2 | 2 | 2 | 1 | 4 | · | 1 |
| **2. Autonomía de la voluntad y sus límites** | I.5 | **Media** | **9 (11%)** | **6** | **6** | **6** | **6** | **3** | **4** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Concepto y fundamento de la autonomía de la voluntad | I.5.1 | | 2 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Consecuencias de la autonomía de la voluntad | I.5.2 | | · | 2 | 2 | 2 | 2 | 1 | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Límites: orden público y buenas costumbres | I.5.3 | | 9 | 2 | 2 | 2 | 2 | 2 | 2 | · | · |
| **3. Elementos esenciales, de la naturaleza y accidentales** | I.6 | **Media** | **10 (12%)** | **6** | **6** | **6** | **6** | **1** | **4** | **·** | **1** |
| &nbsp;&nbsp;&nbsp;Elementos esenciales (generales y especiales) | I.6.1 | | 4 | 2 | 2 | 2 | 2 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Elementos de la naturaleza | I.6.2 | | 3 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Elementos accidentales | I.6.3 | | 2 | 2 | 2 | 2 | 2 | 1 | 1 | · | · |
| **4. Requisitos de existencia y de validez** | I.7 | **Alta** | **21 (26%)** | **5** | **5** | **5** | **5** | **·** | **4** | **·** | **1** |
| &nbsp;&nbsp;&nbsp;Doctrina de los requisitos de existencia y de validez | I.7.1 | | 14 | 4 | 4 | 4 | 4 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Doctrina de los requisitos de eficacia | I.7.2 | | · | 1 | 1 | 1 | 1 | · | 2 | · | · |
| **5. Clasificaciones de los actos jurídicos** | I.8 | **Media** | **9 (11%)** | **20** | **20** | **20** | **20** | **5** | **16** | **1** | **·** |
| &nbsp;&nbsp;&nbsp;Unilaterales, bilaterales y plurilaterales (y convención/contrato) | I.8.1 | | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 1 | · |
| &nbsp;&nbsp;&nbsp;Patrimoniales y de familia | I.8.2 | | · | 1 | 1 | 1 | 1 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Gratuitos y onerosos (conmutativos y aleatorios) | I.8.3 | | 1 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Administración y disposición | I.8.4 | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Entre vivos y por causa de muerte | I.8.5 | | 2 | 1 | 1 | 1 | 1 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Solemnes y no solemnes | I.8.6 | | · | 2 | 2 | 2 | 2 | 1 | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Consensuales y reales | I.8.7 | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Puros y simples y sujetos a modalidad | I.8.8 | | · | 1 | 1 | 1 | 1 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Causales y abstractos | I.8.9 | | · | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Principales y accesorios | I.8.10 | | 1 | 2 | 2 | 2 | 2 | 1 | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Constitutivos, declarativos y traslaticios | I.8.11 | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Instantáneos, de ejecución diferida y de tracto sucesivo | I.8.12 | | · | 1 | 1 | 1 | 1 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Típicos y atípicos | I.8.13 | | 3 | 2 | 2 | 2 | 2 | 1 | 1 | · | · |
| **6. Voluntad: requisitos, manifestación y silencio** | II.A.1-2 | **Baja** | **4 (5%)** | **5** | **5** | **5** | **5** | **·** | **5** | **1** | **·** |
| &nbsp;&nbsp;&nbsp;Conceptos generales y seriedad de la voluntad | II.A.1-2.1 | | · | 1 | 1 | 1 | 1 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Manifestación expresa y tácita | II.A.2.2 (i)-(ii) | | 1 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;El silencio como manifestación de voluntad | II.A.2.2 (iii) | | 1 | 2 | 2 | 2 | 2 | · | 2 | 1 | · |
| **7. Formación del consentimiento (oferta, aceptación, casos especiales)** | II.A.3 | **Baja** | **6 (7%)** | **11** | **11** | **11** | **11** | **·** | **13** | **4** | **1** |
| &nbsp;&nbsp;&nbsp;Voluntad en los actos unilaterales y concepto de consentimiento | II.A.3.1-3.2 | | 1 | 1 | 1 | 1 | 1 | · | 1 | · | 1 |
| &nbsp;&nbsp;&nbsp;La oferta (requisitos, retractación, caducidad) | II.A.3.2 (i) | | 1 | 2 | 2 | 2 | 2 | · | 4 | 2 | · |
| &nbsp;&nbsp;&nbsp;La aceptación (requisitos, plazo) | II.A.3.2 (ii) | | 2 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Momento y lugar en que se forma el consentimiento | II.A.3.2 (iii)-(iv) | | 2 | 2 | 2 | 2 | 2 | · | 2 | 1 | · |
| &nbsp;&nbsp;&nbsp;Negociaciones preliminares | II.A.3.2 (v) | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Casos especiales: licitación, adhesión, autocontrato y electrónicos | II.A.3.3 | | · | 2 | 2 | 2 | 2 | · | 3 | 1 | · |
| **8. Vicios del consentimiento en general** | II.A.4 | **Alta** | **20 (25%)** | **3** | **4** | **4** | **4** | **·** | **2** | **·** | **1** |
| &nbsp;&nbsp;&nbsp;Vicios del consentimiento: enumeración y concepto | II.A.4 | | 20 | 3 | 4 | 4 | 4 | · | 2 | · | 1 |
| **9. Error** | II.A.5 | **Alta** | **36 (44%)** | **30** | **30** | **29** | **30** | **·** | **19** | **3** | **4** |
| &nbsp;&nbsp;&nbsp;Concepto de error (ignorancia, duda, previsión) | II.A.5.1 | | 19 | 4 | 4 | 4 | 4 | · | 2 | 1 | · |
| &nbsp;&nbsp;&nbsp;Error de derecho | II.A.5.2 (i) | | 7 | 2 | 2 | 2 | 2 | · | 3 | 1 | 1 |
| &nbsp;&nbsp;&nbsp;Error de hecho y sus clases | II.A.5.2 (ii) | | 14 | 4 | 4 | 4 | 4 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Error esencial u obstáculo | II.A.5.3 (i) | | 21 | 4 | 4 | 3 | 4 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Error sustancial | II.A.5.3 (ii) | | 20 | 4 | 4 | 4 | 4 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Error sobre calidades accidentales | II.A.5.3 (iii) | | 18 | 4 | 4 | 4 | 4 | · | 2 | 1 | · |
| &nbsp;&nbsp;&nbsp;Error en la persona | II.A.5.3 (iv) | | 12 | 4 | 4 | 4 | 4 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Error en actos bilaterales y unilaterales | II.A.5.4-5.5 | | · | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Error común | II.A.5.6 | | 2 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| **10. Dolo** | II.A.6 | **Alta** | **22 (27%)** | **13** | **13** | **13** | **13** | **·** | **11** | **·** | **3** |
| &nbsp;&nbsp;&nbsp;Concepto de dolo, sus ámbitos y elementos | II.A.6.1 | | 7 | 2 | 2 | 2 | 2 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Clases de dolo (bueno/malo, positivo/negativo, principal/incidental) | II.A.6.2 | | 5 | 2 | 2 | 2 | 2 | · | 3 | · | · |
| &nbsp;&nbsp;&nbsp;Cuándo vicia el consentimiento (bilaterales y unilaterales) | II.A.6.3 | | 10 | 4 | 4 | 4 | 4 | · | 1 | · | 1 |
| &nbsp;&nbsp;&nbsp;Prueba del dolo | II.A.6.4 | | · | 2 | 2 | 2 | 2 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Condonación o renuncia del dolo | II.A.6.5 | | · | 1 | 1 | 1 | 1 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Sanción del dolo y acción de dolo | II.A.6.6-6.7 | | 3 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| **11. Fuerza** | II.A.7 | **Media** | **17 (21%)** | **10** | **10** | **10** | **10** | **·** | **8** | **1** | **3** |
| &nbsp;&nbsp;&nbsp;Concepto y clases de fuerza (física y moral) | II.A.7.1-7.2 | | 5 | 2 | 2 | 2 | 2 | · | 1 | · | 1 |
| &nbsp;&nbsp;&nbsp;Requisitos: injusta, grave y determinante | II.A.7.3 | | 8 | 2 | 2 | 2 | 2 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Persona que ejerce la fuerza | II.A.7.4 | | 2 | 2 | 2 | 2 | 2 | · | 2 | 1 | 1 |
| &nbsp;&nbsp;&nbsp;Prueba, efectos y prescripción de la acción | II.A.7.5-7.7 | | 1 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Temor reverencial | II.A.7.8 | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| **12. Capacidad e incapacidades** | II.B | **Media** | **9 (11%)** | **8** | **8** | **8** | **8** | **·** | **13** | **1** | **3** |
| &nbsp;&nbsp;&nbsp;Concepto y clases de capacidad (goce y ejercicio) | II.B.1-2 | | · | 2 | 2 | 2 | 2 | · | 3 | · | 2 |
| &nbsp;&nbsp;&nbsp;Incapacidad absoluta | II.B.3.1 | | 3 | 2 | 2 | 2 | 2 | · | 4 | · | 1 |
| &nbsp;&nbsp;&nbsp;Incapacidad relativa | II.B.3.2 | | 2 | 2 | 2 | 2 | 2 | · | 4 | 1 | · |
| &nbsp;&nbsp;&nbsp;Incapacidades particulares o especiales | II.B.3.3 | | 1 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| **13. Objeto: concepto y requisitos** | II.C.1-3 | **Alta** | **28 (35%)** | **14** | **14** | **14** | **14** | **·** | **12** | **·** | **2** |
| &nbsp;&nbsp;&nbsp;Concepto de objeto | II.C.1 | | 15 | 4 | 4 | 4 | 4 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Objeto que recae sobre una cosa: real (existente o futura) | II.C.2.1 | | 5 | 2 | 2 | 2 | 2 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Cosa comerciable | II.C.2.2 | | 6 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Cosa determinada o determinable | II.C.2.3 | | 3 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Objeto que recae sobre un hecho: determinado, física y moralmente posible | II.C.3 | | 10 | 4 | 4 | 4 | 4 | · | 3 | · | · |
| **14. Objeto ilícito (1462 a 1466)** | II.C.4 | **Alta** | **24 (30%)** | **18** | **17** | **18** | **18** | **·** | **21** | **1** | **6** |
| &nbsp;&nbsp;&nbsp;Concepto de objeto ilícito y casos en general | II.C.4 | | 14 | 4 | 4 | 4 | 4 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Actos contrarios al derecho público chileno | II.C.4.1 | | 3 | 2 | 2 | 2 | 2 | · | 2 | · | 1 |
| &nbsp;&nbsp;&nbsp;Pactos sobre sucesiones futuras | II.C.4.2 | | 13 | 4 | 4 | 4 | 4 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Enajenación del art. 1464 (cosas incomerciables, intransferibles, embargadas y litigiosas) | II.C.4.3 | | 11 | 4 | 4 | 4 | 4 | · | 10 | 1 | 1 |
| &nbsp;&nbsp;&nbsp;Condonación del dolo futuro | II.C.4.4 | | 1 | 2 | 2 | 2 | 2 | · | 1 | · | 1 |
| &nbsp;&nbsp;&nbsp;Juego de azar, libros prohibidos y actos prohibidos por la ley | II.C.4.5-4.7 | | 1 | 2 | 1 | 2 | 2 | · | 2 | · | 1 |
| **15. Causa** | II.D | **Alta** | **31 (38%)** | **19** | **20** | **18** | **20** | **·** | **17** | **1** | **1** |
| &nbsp;&nbsp;&nbsp;Generalidades: causa eficiente, final y ocasional | II.D.1-2 | | 10 | 3 | 4 | 3 | 4 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Doctrinas de la causa (clásica, italiana, móvil, anticausalista) | II.D.3 | | 1 | 2 | 2 | 2 | 2 | · | 3 | · | · |
| &nbsp;&nbsp;&nbsp;La causa en el Código: ¿acto u obligación?, criterio objetivo o subjetivo, doctrina dual y unitaria | II.D.4 | | 11 | 4 | 4 | 3 | 4 | · | 4 | · | 1 |
| &nbsp;&nbsp;&nbsp;Causa real | II.D.5 | | 1 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Licitud de la causa | II.D.6 | | 11 | 4 | 4 | 4 | 4 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Actos causales y abstractos | II.D.7 | | 1 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Relación de la causa con el error, la fuerza y el dolo | II.D.8 | | 7 | 2 | 2 | 2 | 2 | · | 2 | 1 | · |
| **16. Formalidades y solemnidades** | II.E | **Baja** | **3 (4%)** | **7** | **7** | **7** | **7** | **·** | **10** | **1** | **·** |
| &nbsp;&nbsp;&nbsp;Concepto y clases de formalidades | II.E.1-2 | | · | 1 | 1 | 1 | 1 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Solemnidades (de existencia y de validez) | II.E.2.1 | | 3 | 2 | 2 | 2 | 2 | · | 3 | · | · |
| &nbsp;&nbsp;&nbsp;Formalidades habilitantes | II.E.2.2 | | · | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Formalidades de prueba y medidas de publicidad | II.E.2.3-2.4 | | · | 2 | 2 | 2 | 2 | · | 3 | 1 | · |
| **17. Efectos del acto: partes, terceros y efecto relativo** | III | **Baja** | **0 (0%)** | **·** | **·** | **·** | **·** | **·** | **8** | **1** | **·** |
| &nbsp;&nbsp;&nbsp;Generalidades y efectos esenciales, naturales y accidentales | III.1 | | · | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Partes y terceros (absolutos y relativos) | III.2 | | · | · | · | · | · | · | 3 | 1 | · |
| &nbsp;&nbsp;&nbsp;Efecto relativo y sus excepciones | III.3.1-3.2 | | · | · | · | · | · | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Efecto absoluto o erga omnes | III.3.3 | | · | · | · | · | · | · | 2 | · | · |
| **18. Ineficacia en general** | IV, introducción | **Media** | **8 (10%)** | **2** | **2** | **2** | **2** | **·** | **3** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Ineficacia: concepto y clasificación (invalidez e ineficacia en sentido estricto) | IV (introducción) | | 8 | 2 | 2 | 2 | 2 | · | 3 | · | · |
| **19. Inexistencia jurídica** | IV.A | **Media** | **15 (19%)** | **·** | **·** | **·** | **·** | **·** | **12** | **2** | **·** |
| &nbsp;&nbsp;&nbsp;Concepto, características y origen de la inexistencia | IV.A.1-2 | | 1 | · | · | · | · | · | 3 | · | · |
| &nbsp;&nbsp;&nbsp;Diferencias entre inexistencia y nulidad | IV.A.3 | | · | · | · | · | · | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;¿Distingue el Código la inexistencia? (doctrinas, historia y jurisprudencia) | IV.A.4 | | 6 | · | · | · | · | · | 7 | 2 | · |
| **20. Nulidad: concepto, clases, causales, titulares y saneamiento** | IV.B.1-3 | **Alta** | **39 (48%)** | **30** | **30** | **27** | **31** | **·** | **39** | **1** | **8** |
| &nbsp;&nbsp;&nbsp;Reglas, concepto general y especies de nulidad | IV.B.1.1-3 | | 15 | 4 | 4 | 3 | 4 | · | 4 | · | 2 |
| &nbsp;&nbsp;&nbsp;Terminología y nulidad como regla general | IV.B.1.4-5 | | · | 1 | 1 | 1 | 1 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Diferencias entre nulidad absoluta y relativa | IV.B.1.6 | | 5 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Principios comunes a ambas nulidades | IV.B.1.7 | | · | 1 | 1 | 1 | 1 | · | 5 | · | 1 |
| &nbsp;&nbsp;&nbsp;Nulidad total y parcial; consecuencial y refleja | IV.B.1.8-9 | | · | 1 | 1 | 1 | 1 | · | 3 | 1 | · |
| &nbsp;&nbsp;&nbsp;Nulidad absoluta: concepto, causales y fundamento | IV.B.2.1-3 | | 10 | 4 | 4 | 3 | 4 | · | 3 | · | 1 |
| &nbsp;&nbsp;&nbsp;Nulidad absoluta: quién la declara o pide (juez de oficio, interesado, ministerio público) | IV.B.2.4 | | 14 | 4 | 4 | 4 | 4 | · | 6 | · | 1 |
| &nbsp;&nbsp;&nbsp;Nulidad absoluta: saneamiento (no por ratificación, sí por tiempo) y no opera de pleno derecho | IV.B.2.5-7 | | 9 | 2 | 2 | 2 | 2 | · | 4 | · | · |
| &nbsp;&nbsp;&nbsp;Nulidad relativa: definición, fundamento, causales y características | IV.B.3.1-3 | | 11 | 4 | 4 | 3 | 4 | · | 3 | · | · |
| &nbsp;&nbsp;&nbsp;Nulidad relativa: quiénes pueden alegarla (y el incapaz que no puede) | IV.B.3.4 | | 11 | 3 | 3 | 3 | 4 | · | 3 | · | 2 |
| &nbsp;&nbsp;&nbsp;Nulidad relativa: saneamiento por el transcurso del tiempo | IV.B.3.5 | | 15 | 4 | 4 | 4 | 4 | · | 4 | · | 1 |
| **21. Ratificación o confirmación** | IV.B.3.6 | **Baja** | **3 (4%)** | **2** | **2** | **2** | **2** | **·** | **8** | **1** | **5** |
| &nbsp;&nbsp;&nbsp;Ratificación o confirmación: concepto, clases, características y requisitos | IV.B.3.6 | | 3 | 2 | 2 | 2 | 2 | · | 8 | 1 | 5 |
| **22. Efectos de la nulidad, restituciones, reivindicación y conversión** | IV.B.4 | **Media** | **8 (10%)** | **·** | **·** | **·** | **·** | **·** | **20** | **2** | **3** |
| &nbsp;&nbsp;&nbsp;Efectos de la nulidad entre las partes (restituciones mutuas) | IV.B.4.1-2 | | 1 | · | · | · | · | · | 5 | · | 2 |
| &nbsp;&nbsp;&nbsp;Efectos respecto de terceros y acción reivindicatoria | IV.B.4.3-4 | | 1 | · | · | · | · | · | 8 | · | 1 |
| &nbsp;&nbsp;&nbsp;La conversión del acto nulo | IV.B.4.5 | | · | · | · | · | · | · | 7 | 2 | · |
| **23. Lesión** | IV.C | **Baja** | **6 (7%)** | **8** | **7** | **8** | **8** | **·** | **5** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Concepto de lesión | IV.C.1 | | 2 | 2 | 1 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;¿Es la lesión un vicio del consentimiento? | IV.C.2 | | 3 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Casos de lesión en el Código Civil | IV.C.3 | | 2 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Sanción de la lesión | IV.C.4 | | 1 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| **24. Simulación** | IV.D | **Media** | **8 (10%)** | **·** | **·** | **·** | **·** | **·** | **6** | **·** | **1** |
| &nbsp;&nbsp;&nbsp;Concepto de simulación y su reconocimiento en Chile | IV.D.1-2 | | 6 | · | · | · | · | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Simulación lícita e ilícita y sus requisitos | IV.D.3-4.1 | | 2 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Clases: absoluta y relativa (e interposición de persona) | IV.D.4.2 | | 2 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Sanción, prueba y acción de simulación | IV.D.4.3-4.5 | | 6 | · | · | · | · | · | 2 | · | 1 |
| **25. Inoponibilidad** | IV.E | **Baja** | **3 (4%)** | **·** | **·** | **·** | **·** | **·** | **4** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Concepto de inoponibilidad | IV.E.1 | | · | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Inoponibilidades de forma y de fondo (incluida la acción pauliana) | IV.E.2 | | 2 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Inoponibilidad derivada de la nulidad o resolución | IV.E.3 | | 1 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Cómo se hace valer y diferencias con la nulidad | IV.E.4-5 | | · | · | · | · | · | · | 1 | · | · |
| **26. Fraude a la ley** | IV.F | **Baja** | **1 (1%)** | **2** | **2** | **2** | **2** | **·** | **2** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Fraude a la ley: concepto, requisitos, figuras afines y sanción | IV.F | | 1 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| **27. Otras causales de ineficacia (resolución, resciliación, revocación, caducidad...)** | IV.G | **Baja** | **4 (5%)** | **·** | **·** | **·** | **·** | **·** | **4** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Resolución | IV.G.2 | | 2 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Resciliación | IV.G.3 | | · | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Revocación y desistimiento unilateral | IV.G.4-5 | | 2 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Suspensión, caducidad, terminación, renuncia y muerte | IV.G.1, 6-9 | | 1 | · | · | · | · | · | 1 | · | · |
| **28. Representación (y estipulación por otro, promesa de hecho ajeno)** | V | **Media** | **8 (10%)** | **·** | **·** | **·** | **·** | **·** | **9** | **1** | **3** |
| &nbsp;&nbsp;&nbsp;Concepto, utilidad y clases de representación | V.1-3.2 | | 4 | · | · | · | · | · | 1 | · | 1 |
| &nbsp;&nbsp;&nbsp;Mandato y representación voluntaria | V.3.3 | | 3 | · | · | · | · | · | 2 | 1 | 1 |
| &nbsp;&nbsp;&nbsp;Naturaleza jurídica de la representación | V.4 | | 1 | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Circunstancias personales: capacidad, vicios y buena fe | V.5 | | 1 | · | · | · | · | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Requisitos y efectos de la representación (contemplatio domini, poder) | V.6-7 | | 1 | · | · | · | · | · | 1 | · | 1 |
| &nbsp;&nbsp;&nbsp;Actos sin poder o con extralimitación y su ratificación | V.8-9 | | · | · | · | · | · | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Estipulación para otro y promesa de hecho ajeno | V.10 | | · | · | · | · | · | · | 1 | · | · |
| **29. Modalidades: condición, plazo y modo** | VI | **Baja** | **6 (7%)** | **8** | **8** | **8** | **8** | **·** | **5** | **·** | **·** |
| &nbsp;&nbsp;&nbsp;Condición: concepto y clasificaciones | VI.A.1-2 | | 3 | 2 | 2 | 2 | 2 | · | 2 | · | · |
| &nbsp;&nbsp;&nbsp;Estados y efectos de la condición (suspensiva y resolutoria) | VI.A.3 | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Plazo: concepto, diferencias con la condición, clases y efectos | VI.B | | · | 2 | 2 | 2 | 2 | · | 1 | · | · |
| &nbsp;&nbsp;&nbsp;Modo | VI.C | | 3 | 2 | 2 | 2 | 2 | · | 1 | · | · |
| **Total** | | | | **232** | **232** | **228** | **235** | **12** | **291** | **23** | **47** |
<!-- tablero:fin -->

## Dónde está cada cosa (al 2026-10-10)

| Modelo | Cantidad | Dónde | Estado |
|---|---|---|---|
| Flashcards | **291** (`aj-fc-001` a `291`) | Airtable, base `Digesto Acto Jurídico` (`appBDWY3eCXgxBGpL`), tabla Flashcards | **Publicadas** (2026-10-09): en Airtable con `publicado` y `Verificado`, y en Supabase; cada una ligada a uno de los 29 temas (tabla Temas) y con su `subtema` exacto. Detalle por lote en "Lotes de Flashcards" |
| Evaluación | 128: 12 del Cap. I (3 por tipo, `aj-*-001` a `003`), 30 de Aplicación de Nulidad (`aj-aplic-004` a `033`) 30 de Detección de error de Nulidad (`aj-det-004` a `033`) 27 de Justificación de Nulidad (`aj-just-004` a `030`) y 31 de Discriminación MC de Nulidad (`aj-mc-004` a `034`, base IV-VI) | **Bases aparte desde el 2026-10-10** (ver abajo): `Digesto Acto Jurídico - Evaluación I-III` (`apps4GBOUCo8c5JV6`, temas 1 a 17) y `... - Evaluación IV-VI` (`appjmtz9O5CARhCYe`, temas 18 a 29), cada una con Temas y las 4 tablas | Sin publicar, en `Revisar`, con tema y subtema; **Nulidad (118) publicada el 2026-11-28** |
| Alternativas | 12 (`aj-alt-001` a `012`) | `scripts/alternativas_acto_juridico_2026-10-07_capI.sql` | **SQL sin correr**; entra con `publicado = false`. Cap. I |
| Memorice de definiciones | 7, piloto (`aj-def-001` a `007`) | `scripts/memorice_definiciones_acto_juridico_2026-10-07_piloto.sql` | **SQL sin correr**; entra con `publicado = false` |
| Memorice de artículos | 40 | Supabase `memorice_articulos` | Publicados desde 2026-08-12 |
| Conexiones con otras materias | 61 (`aj-con-001` a `061`) | Airtable, base de AJ, tabla **Conexiones** (creada el 2026-10-10) | En `Revisar`. Extraídas de los 19 recuadros "Conexiones" del manual (`scripts/practica_aj/extraer_conexiones.py` y `subir_conexiones.py`). Una fila por materia conectada, con tema, subtema, sección y dónde está en el otro apunte. **Para qué (Laura):** que los exámenes con IA de toda la materia puedan ir conectando materias. No se sincroniza a Supabase todavía |

**Por qué tres bases (Laura, 2026-10-10):** Airtable permite 1.000
registros por base, y la Evaluación completa de AJ con la regla de 4 y 2
(entre 800 y 1.240 preguntas) no cabía junto a las Flashcards. Para no
hacer menos preguntas por esa sola razón, la Evaluación se partió por
capítulo del manual. La base principal (`Digesto Acto Jurídico`) quedó
con Temas, Flashcards y Conexiones. Las 29 preguntas existentes se
movieron y se verificaron campo por campo; las 4 tablas antiguas se
eliminaron de la base principal (códigos para deshacer en Airtable:
`actafvUjMbKlcQWhO`, `actIRnt2b7vaAkUKR`, `actXwWFy0ox5Jqh2H`,
`actCtKtl07cBLLlsa`). Los scripts (`airtable_aj.py`, `subir_eval.py`,
`tablero_cobertura_aj.py`) y el sync (`EVALUACION_EN_BASES_APARTE`) ya
leen y escriben en la base que corresponde a cada tema. Si un capítulo
volviera a acercarse a 1.000, se parte igual.

Informes de revisión (fuera del repo, en `DERECHO LIBRE/Informes/`):
`Informe_AJ_relevancia_temas.html` (relevancia y tablero por subtema,
se regenera con el script del tablero), `Informe_AJ_practica_capI.html`
(lote 1 de Evaluación, Alternativas y definiciones) e
`Informe_AJ_flashcards_lote2.html` a `lote10.html`.

## Herramientas (scripts del repo)

- `scripts/aj_temas_subtemas.json`: catálogo de los 29 temas y 132
  subtemas, con su relevancia en exámenes y el mapa de Memorice y de los
  recuadros "No confundir".
- `scripts/tablero_cobertura_aj.py`: cuenta en vivo (Airtable +
  Supabase + SQL sin correr) y reescribe el tablero de este archivo y el
  informe de relevancia.
- `scripts/practica_aj/`, el flujo de Flashcards por lote:
  - `extraer.py`: genera en `generado/` el texto plano del manual
    (`manual.txt`) y los recuadros No confundir. Correrlo primero si el
    manual cambió.
  - `lote_fcN.py`: el contenido de cada lote (tarjeta, subtema, respaldo).
    El lote siguiente se escribe en un archivo nuevo con el mismo formato.
  - `subir_fc.py lote_fcN`: asigna ids, revisa (subtema válido, sin
    guiones largos ni etiquetas no permitidas, sin preguntas repetidas) y
    corre `verificar_respaldo.py`; solo con `--subir` y cero problemas
    carga a Airtable sin publicar y en Revisar. Si se intenta subir un
    lote ya cargado, lo frena por preguntas repetidas.
  - `verificar_respaldo.py`: comprueba que cada artículo y autor citado
    esté en la sección del manual indicada como respaldo.
  - `informe_fc.py lote_fcN N "descripción"`: arma el informe de
    revisión del lote en `DERECHO LIBRE/Informes/`.
- Revisión de Flashcards ya cargadas (2026-10-09), sin escribir en Airtable:
  - `revisar_fc.py`: baja todas las Flashcards de Airtable, las cruza con
    los lotes **por el texto de la pregunta** (ojo: `filas_lote_fc6.json`
    quedó con ids corridos, `aj-fc-195` a `207`, porque se volvió a correr
    después de subir; las tarjetas reales del lote 6 son `182` a `194`),
    avisa si alguna se editó en Airtable y agrega controles que
    `verificar_respaldo.py` no hace (comillas literales, artículos y autores
    sin formato). Deja en `generado/revision_fc.json` cada tarjeta con el
    texto de su sección, para la lectura de fondo.
  - `correcciones_revision.py`: las correcciones propuestas (id, nivel,
    problema, texto actual, texto propuesto). `informe_revision.py` arma con
    ellas `Informe_AJ_revision_flashcards.html`.

- Evaluación (2026-10-09 y 10): `airtable_aj.py` (acceso a las tres bases
  y a qué base va cada tema), `lote_aplicN.py` / `lote_detN.py`... (el
  contenido de cada tanda), `subir_eval.py` (revisa y carga; detalle en
  "Siguiente paso exacto"), `informe_eval.py` (informe de revisión).
- Conexiones (2026-10-10): `extraer_conexiones.py` (lee los recuadros
  "Conexiones" del manual a `generado/conexiones.json`) y
  `subir_conexiones.py` (crea la tabla si falta y carga sin duplicar).
- Corrección de la app (2026-10-09, en `scripts/`):
  `prueba_correccion_flexible.py` (mide la corrección contra el banco
  publicado y respuestas de prueba) y `revisar_correcciones_evaluacion.py`
  (junta los reclamos "Lo dije con otras palabras" para revisarlos con IA).

## Pasos para que el contenido llegue a la app, en este orden

1. ~~Llevar a `main` y desplegar los cambios de código del 2026-10-07~~
   **Hecho** (comprobado el 2026-10-08: `app/alternativas.html` y
   `scripts/sync_airtable_supabase.py` ya están en `origin/main`). Sin
   esos cambios, un ítem de AJ publicado aparecería mezclado bajo
   Responsabilidad y una definición de Memorice pediría un número de
   artículo. Las Flashcards viven en Airtable, así que no necesitan
   fusionar esta rama para llegar a la app.
   **Hecho también** el código del 2026-10-09 y 10 (corrección flexible,
   botón de reclamo, sync con `minimo_elementos` y con las bases de
   Evaluación aparte): fusionado y en GitHub el 2026-10-10. La tabla
   `evaluacion_correcciones` ya existe en Supabase.
2. Laura revisa los informes y corrige o aprueba.
3. Flashcards y Evaluación: en Airtable, marcar `publicado` y poner
   `Revision_status = Verificado`; luego correr
   `python3 scripts/sync_airtable_supabase.py`.
4. Alternativas y definiciones: Laura corre los dos SQL en el SQL Editor
   de Supabase (copiar con `pbcopy < ruta/al/archivo.sql`, pegar con
   Cmd+V). Para publicar después de revisar, cada SQL trae en su
   encabezado el `update ... set publicado = true` correspondiente.

## Método: acordado y por acordar (conversación con Laura, 2026-10-07)

Decidido:
- **Se parte por Flashcards**, tema por tema en el orden del manual,
  cubriendo todos los subtemas (ver "Lotes de Flashcards").
- **Los 23 recuadros "No confundir" del manual se convirtieron todos en
  Flashcards** (lote 2, `aj-fc-023` a `045`).
- **La relevancia la marcan los exámenes reales** (sección "Relevancia
  de los temas"), y el tablero de cobertura por tema y subtema es la
  herramienta para decidir dónde faltan preguntas.
- **Los 29 temas en Airtable** (hecho 2026-10-07): la tabla Temas de la
  base de AJ tiene los 29 temas y cada pregunta lleva su subtema exacto.
  Los subtemas viven dentro de su tema; solo el tablero los separa.
- **Tandas chicas: dos temas por tanda** (o uno solo si es grande, como
  la nulidad), para bajar el riesgo. Revisión en un informe HTML por
  lote, que se abre en el navegador al terminar.
- **Control anti-alucinación obligatorio** antes de subir cada lote (ver
  "Lotes de Flashcards").

Por acordar con Laura:
0. ~~Repregunta después de la alternativa~~ **decidido (Laura,
   2026-11-28): no.** Al probar Discriminación en digesto.cl prefirió
   quitar pasos, no agregarlos: se eliminó el cuadro "Justificación (1
   línea)" después de las opciones y el mínimo de 30 caracteres de la
   recuperación libre (solo en Discriminación; en los otros tipos se
   mantiene, porque ahí lo escrito se corrige). Además se corrigió que la
   app mostraba "Correcto. CORRECTO." (la explicación guardada ya trae su
   marca). Cambio en `app/alternativas.html`, verificado en Chrome
   headless; llega a digesto.cl cuando se mezcle con `main`.
1. ~~Cómo trabajar Evaluación y cuántas preguntas~~ **decidido** (2026-10-09
   y 10, ver "Siguiente paso exacto").
2. Qué hacer con el borrador del Cap. I (12 de Evaluación, 12
   Alternativas y 7 definiciones, del 2026-10-07). **Evaluación, en
   curso:** las 6 que caen en los temas 1 a 4 (`aj-aplic-001` y `003`,
   `aj-det-001` y `003`, `aj-just-001` y `002`) se reescribieron con los
   criterios actuales en la tanda 7 (2026-11-29, `lote_<tipo>7p.py`,
   conservan su id, informe de antes y después
   `Informe_AJ_tanda7_borrador_reescrito.html`) y cuentan en la cantidad.
   **Las otras 6 son de clasificaciones** (`aj-aplic-002`, `aj-det-002`,
   `aj-just-003`, `aj-mc-001` a `003`) y se reescribieron igual en la tanda 8
   (2026-11-29, `lote_<tipo>8p.py` y `lote_mc9p.py`, informe
   `Informe_AJ_tanda8_borrador_reescrito.html`). **Evaluación del borrador:
   terminada.**
   Alternativas y definiciones siguen pendientes (puntos 3 y 4).
3. **Alternativas:** viven solo en Supabase (SQL que corre Laura,
   decisión del 2026-07-27). Laura pidió, cuando lleguemos, **revisar cómo
   se generan** antes de seguir.
4. Qué definiciones entran a Memorice (38 en el manual, 7 en el piloto).
   Memorice vive solo en Supabase.
5. ~~Negaciones en la corrección de la app~~ **hecho (Laura lo pidió,
   2026-11-29).** `keywordPresente()` en `app/alternativas.html` ya no da
   una keyword si su última palabra con significado está negada ("no",
   "nunca", "jamás", "tampoco", "ni"; alcance de 4 palabras, cortado por
   puntuación, conectores como "sino", "pero", "que", y por un "es/fue" que
   no va pegado al "no"; "no solo", "no obstante", "no cabe duda" no
   niegan; "no es cierto que" sí niega lo que sigue). Una keyword que ya es
   negativa ("no se presume", "ninguna forma", "sin culpa") no se revisa.
   La misma regla está en `scripts/prueba_correccion_flexible.py`, que usa
   `subir_eval.py`: **mantener las dos iguales** (se comprobó que dan lo
   mismo en 86.366 casos). Medido sobre las 881 preguntas escritas de todas
   las materias: rechaza 48.000 de 52.000 frases que niegan una keyword, y
   solo 7 respuestas modelo perdían un elemento, todas porque lo correcto
   era una negación ("no ocultar hechos", "jamás al dolo"); a esas 7 se les
   agregó una keyword en negativo (`aj-det-040`, `aj-just-032`, `037`,
   `012`, `rc-detect-019`, `re-aplic-009`, `pre-aplic-004`; las cuatro
   publicadas también en Supabase). **Al redactar keywords: si lo correcto
   es una negación, la keyword debe llevar el "no".** Además, sobre la caja
   de respuesta de Aplicación, Detección y Justificación hay un aviso: se
   responde como en el examen de grado, completo y fundamentado (idea de
   Laura en la revisión de la tanda 3). Verificado en Chrome headless; llega
   a digesto.cl cuando la rama se mezcle con `main`.

## Lotes de Flashcards (método acordado el 2026-10-07)

Laura pidió partir por Flashcards: primero convertir los recuadros "No
confundir" y después generar **por tema, cubriendo todos los subtemas**,
en el orden del manual.

- **Lote 2 (2026-10-07), hecho:** 83 Flashcards en Airtable, sin
  publicar y en Revisar, ligadas a su tema y con su subtema exacto.
  `aj-fc-023` a `045`: los 23 recuadros "No confundir" (de todos los
  capítulos). `aj-fc-046` a `105`: 60 nuevas de los temas 1 a 11
  (Capítulo I y II.A, la voluntad), que dejan **al menos una Flashcard en
  cada subtema** de esos temas; los subtemas de relevancia alta llevan
  dos a cuatro. Informe de revisión:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote2.html`.
- **Lote 3 (2026-10-07), hecho:** 24 Flashcards (`aj-fc-106` a `129`)
  de los temas 12 (Capacidad) y 13 (Objeto: concepto y requisitos), todos
  sus subtemas cubiertos. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote3.html`. Laura pidió
  desde este lote **menos temas por tanda (dos)**, para bajar el riesgo.
- **Lote 4 (2026-10-07), hecho:** 36 Flashcards (`aj-fc-130` a `165`)
  de los temas 14 (Objeto ilícito, 21 en total con el recuadro No
  confundir) y 15 (Causa, 17), todos sus subtemas cubiertos; el art. 1464
  lleva 10, por ser el subtema más preguntado del tema. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote4.html`.
- **Lote 5 (2026-10-07), hecho:** 16 Flashcards (`aj-fc-166` a `181`)
  de los temas 16 (Formalidades, 10 con el recuadro No confundir) y 17
  (Efectos, 8), ambos de relevancia baja, por eso una a tres por
  subtema. Cierran los capítulos II y III. El control detectó una cita
  con respaldo mal indicado (art. 1545 en III.2.2, no en III.3.1) y se
  corrigió antes de subir. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote5.html`.
- **Lote 6 (2026-10-07), hecho:** 13 Flashcards (`aj-fc-182` a `194`)
  de los temas 18 (Ineficacia en general, 3) y 19 (Inexistencia, 12 con
  los dos recuadros No confundir); la discusión de si el Código distingue
  la inexistencia (Claro Solar, Alessandri, historia del art. 1683)
  lleva 7. Informe: `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote6.html`.
- **Lote 7 (2026-10-08), hecho:** 38 Flashcards (`aj-fc-195` a `232`)
  del tema 20 (Nulidad) solo, IV.B.1 a IV.B.3.5, sus 11 subtemas
  cubiertos. Más carga en lo más preguntado: quién pide o declara la
  nulidad absoluta (6), principios comunes (5) y saneamiento de la
  relativa (4). Control sin fallos al primer intento. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote7.html`.
- **Lote 8 (2026-10-08), hecho:** 25 Flashcards (`aj-fc-233` a `257`)
  de los temas 21 (Ratificación, 7) y 22 (Efectos de la nulidad, 18:
  partes 5, terceros y acciones 8, conversión 5). Se evitó repetir lo ya
  cubierto (los 3 recuadros No confundir del lote 2 y el art. 1692 del
  lote 7, que aquí solo aparece por la regla de no extender la suspensión
  por analogía). Control sin fallos al primer intento. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote8.html`.
- **Lote 9 (2026-10-08), hecho:** 21 Flashcards (`aj-fc-258` a `278`)
  de los temas 23 a 27 (Lesión 5, Simulación 6, Inoponibilidad 4, Fraude
  a la ley 2, Otras causales 4), ya con el criterio de **pocas tarjetas**:
  una por subtema, dos solo donde el subtema junta ideas distintas. Cierra
  el Capítulo IV. Control sin fallos al primer intento. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote9.html`.
- **Lote 10 (2026-10-08), hecho, el último:** 13 Flashcards (`aj-fc-279`
  a `291`) de los temas 28 (Representación, 8) y 29 (Modalidades, 5), con
  el criterio de pocas tarjetas. Control sin fallos al primer intento.
  Con este lote, **los 132 subtemas del manual tienen al menos una
  Flashcard** (comprobado en el tablero). Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_flashcards_lote10.html`.
- **Criterio de cantidad usado:** al menos una por subtema; dos a cuatro
  en los subtemas que más aparecen en exámenes (error esencial y
  sustancial, error en la persona, clases de dolo, requisitos de la
  fuerza, etc.). Una idea por tarjeta, con el artículo cuando el manual
  lo cita, y el pasaje del manual que la respalda.
- **Desde el tema 23 (IV.C Lesión) en adelante, pocas tarjetas** (Laura,
  2026-10-08): lo más relevante ya se tocó. Basta **una por subtema**, y
  dos solo donde el subtema tenga dos ideas que no caben en una tarjeta.
  No se agregan tarjetas de detalle doctrinal fino.
- **Control anti-alucinación (obligatorio en cada lote):** cada tarjeta se
  redacta solo desde el texto del manual leído en ese momento, con su
  respaldo (sección exacta). Antes de subir, un script comprueba que cada
  artículo y cada autor citado aparezca **en esa misma sección** del
  manual (no solo en alguna parte), que no haya guiones largos ni
  etiquetas no permitidas y que ninguna pregunta repita una existente; si
  algo falla, no se sube. Lotes 2 a 10: 269 tarjetas, ninguna subida con fallos.

## Siguiente paso exacto

**Revisión de Laura cerrada (2026-11-26):** revisó por muestra las tandas
de Detección de error y la tanda 1 de Justificación (y varias de
Aplicación). Con sus criterios se hizo una pasada por las 77 preguntas de
Nulidad (18 cambiaron; informe
`DERECHO LIBRE/Informes/Informe_AJ_cambios_nulidad.html`), y aprobó las 5
que se le indicaron. Criterios en "Reglas y decisiones que no cambian".
Las correcciones se aplican con `subir_eval.py lote_<x> --actualizar`; si
cambia el caso o el enunciado, primero hay que actualizar ese texto en
Airtable por su id, porque `--actualizar` reconoce los ítems por caso +
enunciado. Ojo: correr `subir_eval.py` sin opciones reescribe
`generado/filas_<lote>.json` con ids nuevos; antes de generar un informe
de un lote ya cargado, correrlo con `--actualizar`.
**Justificación, tanda 2: aprobada por Laura con sus cambios (2026-11-27).**
10 preguntas, `aj-just-021` a `030` (`lote_just2.py`), informe
`DERECHO LIBRE/Informes/Informe_AJ_just2.html`. Laura las revisó todas;
de sus tres dudas salieron dos criterios (los elementos deben calzar con
lo que se pregunta, en ambos sentidos; ninguna repregunta cuya respuesta
sea "nada" o sugiera una regla equivocada). La pasada cambió 4: 027 y 029
(las suyas), 023 y 026; la 028 queda igual. Informe de cambios:
`DERECHO LIBRE/Informes/Informe_AJ_cambios_just2.html`, aprobado,
incluida la frase nueva de la respuesta modelo de 029 (la acción de
nulidad nace con el acto aunque las obligaciones tengan plazo o
condición), que es aclaración y no cita del manual. Quedaron 10 y no 13: se sacaron la sanción del
error esencial (tema Error) y la de la lesión (tema Lesión), y no se
preguntan los requisitos de la fuerza y del dolo (sus temas). Al llegar a
esos temas, esas preguntas se hacen allá.

**Orden de lo que sigue (acordado con Laura el 2026-11-27):**
1. ~~Cerrar Justificación tanda 2~~: aprobada el 2026-11-27.
2. **Discriminación MC de Nulidad: 25 preguntas aprobadas por Laura
   (2026-11-28); falta la tanda 3.** Tanda 1:
   `aj-mc-004` a `019` (`lote_mc1.py`, informe
   `DERECHO LIBRE/Informes/Informe_AJ_mc1.html`, "Qué revisar" 10 de 16).
   Tanda 2: `aj-mc-020` a `028` (`lote_mc2.py`, informe
   `Informe_AJ_mc2.html`, "Qué revisar" 6 de 9). **Revisión de Laura
   (2026-11-28), tanda 2:** 020, 022 y 023 aprobadas; 025, 026 y 028
   corregidas con sus indicaciones (sacar del caso o del enunciado lo
   que la alumna debe deducir), y con ese criterio se corrigió también el
   caso de 007. **Tanda 1, revisión de Laura (2026-11-28):** 004, 011,
   012, 014, 015, 018 y 019 aprobadas (012 y 019 "muy buenas"); 006 (se
   sacó "cuyo objeto es por eso ilícito": la alumna lo deduce del art.
   1466), 007 (distractor B reemplazado: confunde el orden público de
   las reglas con una facultad del ministerio público) y 010 (opción B
   con la lucidez al momento de la venta, y su explicación: con
   interdicción no se puede probar lucidez, art. 465) corregidas. En la
   pasada se cambiaron además los casos de 008, 016 y 019 (hechos del
   engaño en vez de "dolo determinante"); Laura los aprobó. **Las 25
   quedan aprobadas.** **Tanda 3 (2026-11-28): `aj-mc-029` a `034`
   (`lote_mc3.py`, informe `Informe_AJ_mc3.html`, "Qué revisar" 4 de 6),
   **aprobada por Laura sin cambios (2026-11-28).** Los seis subtemas
   importantes quedan en 4 y el total en 31 (tope).
3. ~~Publicar Nulidad completa~~: **hecho el 2026-11-28.** 118 preguntas
   (30 Aplicación, 30 Detección de error, 27 Justificación, 31
   Discriminación MC) con `publicado` y `Verificado` en la base IV-VI, y
   sync a Supabase. Desde la worktree el sync no encuentra el `.env`: se
   corre cargando las claves del `.env` del repo principal en el entorno.
   **Siguiente: el punto 4, tema Error.**

**Tandas por tema completo (decisión de Laura, 2026-11-28):** se mantiene
la regla completa de cantidad (4 por tipo en subtemas con 10+ exámenes, 2
en el resto; faltan ~1.100 para AJ), pero **cada tanda pasa a ser un tema
(o un grupo de temas chicos) con sus 4 tipos juntos**, ~110 a 135
preguntas. **Ritmo (Laura, 2026-11-28): dos tandas por día; Claude las
prepara de noche y Laura las revisa en la mañana**, mientras Claude prepara
las siguientes. Laura revisa 1 de cada 3 (~40 por tanda, ~1,6 horas). Calendario en el mapa de metas (Airtable "Digesto · Mapa de
metas", tareas "Acto Jurídico · preguntas tanda N de 11"):
30 nov: 3 Error y 4 Causa, vicios en general, ratificación e ineficacia
en general; 1 dic: 5 Objeto y objeto ilícito y 6 Dolo, fuerza y lesión;
2 dic: 7 Cap. I y modalidades y 8 Clasificaciones y fraude a la ley;
3 dic: 9 Voluntad, formación del consentimiento, capacidad y formalidades
y 10 Efectos del acto, inexistencia, efectos de la nulidad y simulación;
4 dic: 11 Inoponibilidad, otras causales y representación, y decidir
Alternativas y Memorice. Laura medirá cuánto se demora de verdad y se
ajusta.

**Tanda 3, Error (tema 9): hecha el 2026-11-28, revisada por Laura el
2026-11-29 (10 por tipo), corregida con sus comentarios y publicada el
2026-12-01.** 119 preguntas
en la base I-III, sin publicar y en Revisar:
`aj-aplic-034` a `063` (`lote_aplic3.py`), `aj-det-034` a `063`
(`lote_det3.py`; `lote_det3_resto.py` solo sirvió para subir las 20 que
faltaron cuando se cortó la conexión), `aj-just-031` a `060`
(`lote_just3.py`) y `aj-mc-035` a `064` (`lote_mc4.py`). Índice de la
tanda: `DERECHO LIBRE/Informes/Informe_AJ_tanda3_Error.html`, con los
cuatro informes y 10 "Qué revisar" en cada uno (40 en total). En la
relectura se cambiaron diez casos de Aplicación que reusaban los ejemplos
del manual con sus mismos nombres: **los casos deben ser siempre
escenarios propios, no los ejemplos del manual.**
Cambios de la revisión de Laura (2026-11-29; informe
`DERECHO LIBRE/Informes/Informe_AJ_tanda3_cambios_revision.html`):
`aj-aplic-039` (don Arturo "convencido", "lo obliga"); `047` sin el
elemento de doctrina extranjera (lo reemplaza "no es error esencial: las
partes coinciden en el acto y en la cosa", porque se exigen 3); `050` con
"puede probar en contrario"; `051` con keywords menos estrictas (su
respuesta corta ahora aprueba); `aj-det-049` sin la corrección del modelo
francés; `059` con otra repregunta en el primer elemento; `aj-just-035` sin
el Código italiano (enunciado, respuesta y elemento); `039` con "constituye
un vicio" y sin keywords que se obtenían solo nombrando las sanciones (la
respuesta de Laura, "no recoge la distinción entre nulidad absoluta,
inexistencia y nulidad relativa", aprobaba con 3 de 4; ahora saca 1);
**`aj-just-043` eliminada** (respaldo en
`scripts/practica_aj/generado/eliminada_aj-just-043.json`); `048` dice en la
respuesta que el Código agregó la calidad esencial y sus keywords calzan con
la repregunta (sin "boetsch"); `055` sin números de ley o artículo como
keywords y con "fines del matrimonio" y "determinantes para consentir";
`aj-mc-047` con nulidad relativa (otra razón) en vez de la inexistencia en
la B (D sigue siendo la única correcta: solo las dos primeras posturas
parten de que el error impide el consentimiento, manual II.A.5.3 c);
`060` sin "con el criterio restrictivo". **Criterio nuevo de Laura: nada de
doctrina ni legislación extranjera que el alumno deba saber** (escrito en
`docs/prompts-practica/nucleo.md`); se aplicó también a las tandas 6 y 7
sin esperar su revisión: `aj-aplic-147` (lesión: el segundo elemento pasó
a "el comprador también sufre lesión enorme"), `aj-det-148` (reescrita sin
lo extranjero), `aj-mc-149` y `158` (solo explicaciones), `aj-aplic-156`,
`aj-det-001` y `aj-just-153` (negocio jurídico: fuera "viene de la doctrina
comparada alemana e italiana"). Los tribunales extranjeros (art. 1462) y la
historia francesa de la causa se dejaron: son derecho chileno o tradición.
**Decidido con Laura (2026-12-01):** Error publicada; **`aj-det-148`
eliminada** (sin lo extranjero repetía a `aj-det-149`; respaldo en
`scripts/practica_aj/generado/eliminada_aj-det-148.json`, la tanda 6 queda
con 30 de Detección); `aj-just-051` se deja como está; la coma de
`aj-aplic-039` se deja así.

**Tanda 4, Causa (tema 15), vicios del consentimiento en general (tema 8),
ineficacia en general (tema 18) y ratificación (tema 21): hecha el
2026-11-28, revisada por Laura y publicada el 2026-12-01 (108 tras
eliminar `aj-aplic-070`, `aj-just-068` y `073`; ver abajo).** Se cargaron
111 preguntas (Causa y vicios en la base I-III; ineficacia y ratificación
en la IV-VI): `aj-aplic-064` a `090` (`lote_aplic4.py`, 27),
`aj-det-064` a `091` (`lote_det4.py`, 28), `aj-just-061` a `088`
(`lote_just4.py`, 28) y `aj-mc-065` a `092` (`lote_mc5.py`, 28). Por tipo:
Causa 20 (4 en generalidades, la causa en el Código y licitud; 2 en
doctrinas, causa real, actos abstractos y relación con los vicios), vicios
en general 4 (3 en Aplicación: la sección son seis párrafos y una cuarta
repetía un punto), ineficacia en general 2 y ratificación 2. Índice:
`DERECHO LIBRE/Informes/Informe_AJ_tanda4_Causa.html`, con los cuatro
informes y 9 "Qué revisar" en cada uno (36 en total). Decisiones de la
tanda: la ratificación no repite lo que ya preguntó Nulidad (que la
absoluta no se ratifica, quién ratifica); en Discriminación MC,
`POSICION` al final de `lote_mc5.py` reparte la correcta (7 por letra) y
las palabras absolutas ("nunca", "siempre", "solo", "cualquier") quedaron
repartidas entre correctas e incorrectas (antes "nunca" salía 10 veces,
todas en incorrectas); la sanción del fraude a la ley es discutida en el
manual (IV.F.5), no darla por nulidad absoluta. Los ítems de ineficacia
en general citan como respaldo `IV` (la introducción del capítulo), que
el control lee como todo el capítulo: no llevan artículos y se revisaron
a mano. **Relectura de fondo (ya cargada):** en los casos de nulidad
absoluta, quien la pide **no puede ser quien celebró el acto sabiendo o
debiendo saber el vicio** (art. 1683): que la pida un tercero, el fiscal
judicial o la parte que no sabía, o que el vicio conste en el documento
para que el juez la declare de oficio (vale para Objeto ilícito, que
viene). Lo que el manual atribuye a un autor (VIAL: la víctima no elige la
nulidad absoluta, la presunción de causa, cómo busca el juez el motivo
real) va como "la doctrina que ha tratado el punto". `aj-aplic-088`
cambió de una cesión no notificada (dos ejemplos del manual) a una venta
de cosa ajena.

**Revisión de Laura de la tanda 4 y de Aplicación de la tanda 5
(2026-12-01), aplicada y cargada en Airtable (sin publicar).** Informe
de cambios: `DERECHO LIBRE/Informes/Informe_AJ_tandas4y5_cambios_revision.html`
(17 cambios suyos y 7 de la pasada). Eliminadas `aj-just-068` y `073`
(historia de la causa; respaldo en `generado/eliminada_<id>.json`). Los
criterios nuevos quedaron en `docs/prompts-practica/nucleo.md` (autores
extranjeros, roles y números de ley fuera de las palabras clave;
Aplicación sin comentaristas; historia; distractores de MC). Se creó la
base de Airtable **Digesto · Jurisprudencia por revisar**
(`appzL19W59YR161Ps`, tabla Fallos) con el rol 3671-1998. **Decidido
con Laura (2026-12-01):** `aj-det-066` queda; `aj-aplic-070` eliminada
(respaldo en `generado/`); la tanda 4 se publicó (108 con `publicado` y
`Verificado`, sincronizada: 345 filas `acto_juridico` en Supabase).
**Pasada de los criterios nuevos por las tandas 5 a 8 (2026-12-01, pedida
por Laura, sin esperar su revisión):** 20 MC con distractores que se
descartaban sin saber derecho (`lote_mc6`, `mc7`, `mc8`, `mc9`),
palabras clave con números de ley, artículos de otra materia o fechas
(Ley 19.971, art. 318 del Código Bustamante, Ley 19.995, Ley 19.947, Ley
18.010, arts. 956 y 1226, "1853", "siglo XVIII"), dos Aplicación con un
amigo que opinaba (`aj-aplic-148` y `172`, ahora lo sostiene una parte) y
`aj-det-159` (el error del alumno era una fecha). Informe:
`DERECHO LIBRE/Informes/Informe_AJ_tandas5a8_pasada_criterios.html`.
Quedaron igual, a propósito: autores chilenos como palabra clave
alternativa, artículos centrales del tema, Aplicación donde afirma una
parte o su abogado, y la historia de la lesión (tradición del Código).
**Pendiente de Laura:** revisar las tandas 7, 8 y 9 (la 6 ya la revisó, ver abajo). **Ojo técnico:** `subir_eval.py` a veces se
cuelga esperando a Airtable (sin tiempo límite); si pasa, correrlo con
`socket.setdefaulttimeout(60)` y reintentar.
Si se corrige el caso o el enunciado de un ítem ya cargado, primero se
parcha en Airtable por id (así se hizo con `aj-aplic-068`, `088`, `095`
y `121`).

**Tanda 5, Objeto (tema 13) y objeto ilícito (tema 14): hecha el
2026-11-28; revisada por Laura y corregida el 2026-12-01 (Aplicación en la
mañana; Detección, Justificación y MC en la tarde) y publicada el
2026-12-01 (127 con `publicado` y `Verificado`, sincronizada).**
Cambios de la segunda revisión (17, cargados en Airtable con
`--actualizar`; informe
`DERECHO LIBRE/Informes/Informe_AJ_tanda5_cambios_revision.html`): fuera
autores, artículos y "1683" de palabras clave (`aj-det-108`, `118`, `119`,
`aj-just-104`, `113`); `aj-just-105` ya no exige artículos que el enunciado
no pide (el Código no usa la expresión siempre en el mismo sentido);
`aj-mc-108` reformulada (cómo construye la doctrina la definición);
distractores nuevos en `aj-mc-110`, `117` y `120`; `aj-mc-124` sin "el
contrato producirá sus efectos" (la multa es la otra sanción del art. 10).
**`aj-det-123` eliminada** (libertad de opinión, más constitucional;
respaldo en `generado/eliminada_aj-det-123.json`). `aj-just-094` anotada
para compraventa en `docs/manuales/material_para_contratos.md`.
**Decidido con Laura:** la opción B de `aj-mc-105` es ahora la
imposibilidad física ("la aduana revisa todo"); `aj-just-094` queda en AJ
y también en compraventa. Originalmente 128 preguntas en la base
I-III, sin publicar y en Revisar: `aj-aplic-091` a `122`
(`lote_aplic5.py`), `aj-det-092` a `123` (`lote_det5.py`), `aj-just-089`
a `120` (`lote_just5.py`) y `aj-mc-093` a `124` (`lote_mc6.py`; la
numeración de los lotes MC va un número adelante). 32 por tipo: 4 en
concepto de objeto, objeto que es un hecho, concepto de objeto ilícito,
sucesiones futuras y art. 1464; 2 en los otros seis subtemas. Índice:
`DERECHO LIBRE/Informes/Informe_AJ_tanda5_Objeto.html`, con los cuatro
informes y 11 "Qué revisar" en cada uno (44 en total). Prueba propia en
los tres tipos escritos (respuesta correcta en palabras propias aprueba,
equivocada con vocabulario del tema no aprueba; en Detección, el párrafo
del alumno no obtiene elementos): script temporal, no está en el repo.
En MC, correcta 8 por letra, la más larga solo en 7 de 32, y las
palabras absolutas también en opciones correctas. Una MC en negativo
("¿cuál NO tiene objeto ilícito?", `aj-mc-110`), la primera de AJ:
preguntarle a Laura si le gusta. Ajustes de una revisión antes de subir:
quien pide la nulidad absoluta nunca es quien celebró el acto sabiendo el
vicio (`aj-aplic-105`: un acreedor; `aj-aplic-116`: consulta el
comprador; aceptación y repudiación en vida del causante preguntadas como
"qué valor tienen", `aj-aplic-111` y `aj-mc-113`, igual que los acuerdos
para falsificar una licencia y sobornar a un aduanero, `aj-aplic-103` y
`aj-mc-105`, donde ya nadie exige cumplir; en la deuda de dados de
`aj-aplic-121` el pagaré deja a la vista el vicio, para que el juez
declare la nulidad de oficio, con `IV.B.2` como respaldo); se sacaron
calificaciones de los casos (culpa grave, derecho intransferible, decreto
nulo); se cambió un nombre y un ejemplo del manual (Trinidad, la red de
pesca); y no se pregunta la devolución de lo pagado por un objeto ilícito
(art. 1468, efectos de la nulidad). Si se corrige el caso o el enunciado
de un ítem ya cargado, primero se parcha ese texto en Airtable por su id
y luego se corre `--actualizar` (así se hizo con `aj-aplic-105`).

**Tanda 6, Dolo (tema 10), Fuerza (tema 11) y Lesión (tema 23): hecha el
2026-11-29; revisada por Laura, corregida y publicada el 2026-12-02.**
Cambios de su revisión (18, cargados con `--actualizar`; los casos que
cambiaron se parcharon antes por id; informe
`DERECHO LIBRE/Informes/Informe_AJ_tanda6_cambios_revision.html`):
casos más claros en `aj-aplic-134` (Sebastián quería vivir del arriendo) y
`139` (la amenaza sobre Rosa va dirigida a doña Inés); `aj-det-133`, `136`
y `146` con el caso recortado; `aj-det-136` sin la renuncia a los
gananciales; `aj-det-142` con "circunstancia externa" como palabra clave
(el caso ya no la dice) y sin "19.947"; **`aj-det-144` reescrita** (era
demasiado obvia: ahora la fuerza moral "da nulidad absoluta" y "todos
coinciden" en la inexistencia de la física); `aj-just-130` con los cinco
casos de presunción repartidos en tres elementos (cualquier trío aprueba);
palabras clave en `aj-aplic-132`, `aj-just-123`, `133`, `136`, `147`, `149`
(además "reducir la hipoteca" pasó a "reducirse al duplo": aprobaba una
respuesta equivocada) y `151`; opciones en `aj-mc-151` (D: error
esencial), `153` y `154` (B de Laura; la A cambió para no repetirla).
`aj-det-148` ya estaba eliminada. `aj-det-152`: "taxativ" a propósito.
Criterios nuevos en `docs/prompts-practica/nucleo.md`. `aj-aplic-145` queda como estaba (Laura, 2026-12-02). Publicada: 123 con
`publicado` y `Verificado` en las dos bases, y sync.
**Para las preguntas de Familia y las transversales (Laura, 2026-12-02):**
el plazo de la rescisión de la renuncia a los gananciales (cuatro años
desde la disolución, art. 1782 inc. 3°, que antes estaba en `aj-det-136`)
y la fuerza en el matrimonio por una circunstancia externa (Ley de
Matrimonio Civil, art. 8 Nº 3; `aj-det-142` queda también en AJ).
Lo que sigue es la descripción original de la tanda. 124 preguntas, sin publicar
y en Revisar (dolo y fuerza en la base I-III; lesión en la IV-VI):
`aj-aplic-123` a `153` (`lote_aplic6.py`), `aj-det-124` a `154`
(`lote_det6.py`), `aj-just-121` a `151` (`lote_just6.py`) y `aj-mc-125` a
`155` (`lote_mc7.py`). 31 por tipo: 4 en cuándo el dolo vicia el
consentimiento (único subtema con 10+ exámenes), 2 en el resto, y **1 en
la condonación del dolo**: el art. 1465 ya estaba en los cuatro tipos de
la tanda 5, y aquí solo cabe el ángulo del vicio (el perdón exige que la
víctima conozca el engaño). Requisitos de la fuerza tiene 8 exámenes, así
que lleva 2. Índice: `DERECHO LIBRE/Informes/Informe_AJ_tanda6_Dolo_fuerza_lesion.html`,
con los cuatro informes y 11 "Qué revisar" en cada uno (44 en total).
Prueba propia en los tres tipos escritos (respuesta correcta en palabras
propias aprueba; equivocada con vocabulario del tema no; en Detección, el
párrafo del alumno no obtiene elementos): script temporal, no está en el
repo. Salieron palabras clave que aprobaban negaciones ("presume el dolo"
ante "la ley nunca lo presume") y palabras sueltas ("testamento",
"herencia"), y se cambiaron. En MC, correcta 8/8/7/8 por letra, la más
larga en 10 de 31, la semi correcta también rotada de letra (la A tiene la
conclusión correcta en 16 de 31), "siempre" y "nunca" también en correctas; ninguna en
negativo (Laura aprobó el formato después, el 2026-11-29: ver Reglas). Decisiones: casos con
hechos (no "doloso", "grave", "lesión enorme"); la sanción de la fuerza
física, la simple mentira, la fuerza injusta de la doctrina moderna y la
persona querida que el art. 1456 no nombra van como discutidos; el art.
1890 se pregunta sin cifras (el manual lo resume); lo que Nulidad dejó
para aquí (requisitos de fuerza y dolo, sanción de la lesión) quedó
cubierto, sin repetir lo que Nulidad ya preguntó en cada tipo.

**Tanda 7, Cap. I sin las clasificaciones (temas 1 a 4) y Modalidades
(tema 29): hecha el 2026-11-29, esperando la revisión de Laura.** 114
preguntas nuevas, sin publicar y en Revisar (temas 1 a 4 en la base I-III;
modalidades en la IV-VI): `aj-aplic-154` a `181` (`lote_aplic7.py`),
`aj-det-155` a `182` (`lote_det7.py`), `aj-just-152` a `179`
(`lote_just7.py`) y `aj-mc-156` a `185` (`lote_mc8.py`). Más las 6 del
borrador del 2026-10-07 que caen en estos temas, reescritas con su mismo id
(`lote_aplic7p.py`, `lote_det7p.py`, `lote_just7p.py`; el texto anterior
quedó en `generado/previas_tanda7_antes.json`). 30 por tipo contando el
borrador: 4 en requisitos de existencia y de validez (único subtema con
10+ exámenes), 2 en el resto y 1 en los cuatro subtemas muy chicos (la
teoría en el Código, hechos jurídicos, acto y negocio jurídico, doctrina de
los requisitos de eficacia). La introducción del Cap. VI (características
de las modalidades, actos que no las admiten) no tiene subtema propio y va
en "Condición: concepto y clasificaciones". Las clasificaciones (tema 5)
van en la tanda 8, como dice el calendario. Índice:
`DERECHO LIBRE/Informes/Informe_AJ_tanda7_Cap1_modalidades.html`, con los
cuatro informes (10 "Qué revisar" en cada uno, 40 en total) y el de antes y
después del borrador. Prueba propia en una muestra de 22 de los tres tipos
escritos (correctas en palabras propias aprueban, equivocadas con el
vocabulario del tema no; dos elementos de Justificación se endurecieron
porque una enumeración en el grupo equivocado sacaba 2 de 3). En MC:
correcta 8/7/7/8 por letra, semi correcta 7/8/8/7 (cada letra con la
conclusión correcta en 15 de 30), la más larga en 8 de 30, absolutas
también en correctas, y **tres en negativo** (`aj-mc-157`, `173`, `179`).
Decisiones: los casos no usan ni los ejemplos ni los **nombres** de las
personas de los ejemplos del manual. Una revisión después de cargar
encontró nombres (Gonzalo, Rocío, Cristóbal, Constanza, Diego) y, peor,
**ejemplos del manual con otros nombres** (testimonio comprado del Maxi,
la donación de Gonzalo y la Antonia, los tres modos de VI.C.3, la tía que
muere antes de cierta edad): se rehicieron y se parcharon en Airtable.
**Control nuevo:** comparar los hechos del caso con los ejemplos de la
sección (no solo los nombres); un script temporal busca además frases de 4
palabras compartidas con el manual. También se cambió `aj-mc-157` (la
caminata se descartaba sin saber derecho) por "¿cuál NO es un acto
jurídico?" con cuatro conductas con efectos jurídicos, se quitaron unas
comillas que delataban la cláusula en `aj-mc-179`, y la vaca muerta de
`aj-mc-173` pasó a un auto quemado (Nulidad ya tiene un caballo muerto en
MC, `aj-mc-022`); la condición suspensiva
meramente potestativa del deudor va como "nula, según la jurisprudencia"
sin citar el art. 1478, que el manual no trae; el art. 1802 como elemento
accidental que afecta la existencia; no se preguntan los argumentos sobre
la inexistencia (tema 20) ni los efectos de la condición resolutoria tácita
(tema 27).
**Tanda 8, Clasificaciones (tema 5) y fraude a la ley (tema 26): hecha el
2026-11-29, esperando la revisión de Laura.** 82 preguntas nuevas, sin
publicar y en Revisar (clasificaciones en la base I-III; fraude en la IV-VI):
`aj-aplic-182` a `202` (`lote_aplic8.py`), `aj-det-183` a `203`
(`lote_det8.py`), `aj-just-180` a `200` (`lote_just8.py`) y `aj-mc-186` a
`204` (`lote_mc9.py`). Más las 6 del borrador del 2026-10-07 que son de
clasificaciones, reescritas con su mismo id (`lote_aplic8p.py`,
`lote_det8p.py`, `lote_just8p.py`, `lote_mc9p.py`; el texto anterior quedó en
`generado/previas_tanda8_antes.json`; los casos de `aj-aplic-002`,
`aj-mc-002` y `aj-mc-003` se parcharon antes en Airtable). 22 por tipo
contando el borrador, 88 en total: ningún subtema llega a 10 exámenes, así
que 2 por tipo, y 1 en los cuatro de un párrafo o menos (patrimoniales y de
familia, entre vivos y por causa de muerte, puros y simples, instantáneos y
de tracto sucesivo). **Actos causales y abstractos (I.8.9) no lleva
preguntas:** el manual remite a la causa y la tanda 4 ya tiene 2 de actos
abstractos por tipo (T16.6); por eso el tablero lo muestra vacío. El fraude
a la ley, un solo subtema con 1 examen, lleva 2 por tipo. Son 88 y no las
110 a 135 del calendario: el número salía de repetir. Índice:
`DERECHO LIBRE/Informes/Informe_AJ_tanda8_Clasificaciones_fraude.html`, con
los cuatro informes (7 "Qué revisar" en cada uno, 28 en total) y el de antes
y después del borrador (`Informe_AJ_tanda8_borrador_reescrito.html`).
Cambios del borrador: palabras clave al día en las tres escritas; las tres MC
al formato actual con semi correcta (001 y 003 se adivinaban por descarte);
`aj-mc-002` era el ejemplo del manual de las hermanas que venden juntas y
pasó a cuatro amigos que contratan un viaje; a `aj-mc-003` se le quitó del
caso la calificación (cuánto pagaría Matías si Rosa vivía poco o mucho).
Prueba propia en una muestra de 24 de los tres tipos escritos: apareció una
equivocada que aprobaba (`aj-det-196`: "no garantizan" y "no valen" calzaban
con "garantizan... aunque no haya boda") y se cambió, junto con su gemela
`aj-aplic-195`. **Ojo con las palabras clave que empiezan con "no"**: en las
clasificaciones la respuesta equivocada suele tener un "no" cerca de la misma
palabra. **Pendiente para decidir con Laura (límite de la app, no de la
tanda):** una prueba con respuestas que dicen lo contrario con las mismas
palabras ("es traslaticia, no declarativa") aprobó en 12 de 15, porque
`keywordPresente()` no distingue "es" de "no es"; afecta a todas las tandas y
solo se arregla enseñándole a la app a detectar negaciones. Revisión antes de
entregar (ya cargada): `aj-mc-195` (solo el arriendo venía sin entrega; ahora
se entregan las llaves), `aj-mc-189` (la correcta pasó de cobrar rentas a
contratar un seguro), `aj-aplic-194` (el banco dice algo claramente
equivocado), los bienes donados de `aj-aplic-202` y `aj-mc-204` (se parecían
al ejemplo del Gastón) y 21 nombres que el manual usa en sus ejemplos
(**revisar los nombres contra todo el manual, no solo la sección**). En MC: correcta 6/5/5/6 por letra (contando el borrador), semi
correcta 6/5/7/4, la más larga en 5 de 22 (al principio era 12 de 19: se
acortaron las correctas), "siempre" y "todo" también en correctas, y **tres
en negativo** (`aj-mc-186`, `189`, `195`). Fronteras: formalidades (tema 17),
causa (tema 16), modalidades en detalle (tema 29, no se pregunta el modo) y
simulación (tema 24, el fraude se compara con ella solo desde el fraude); la
relación del fraude con la causa ilícita ya está en la tanda 4. La sanción de
la solemnidad de existencia y la del fraude no normado van como discutidas.
**Tanda 9, Voluntad (tema 6), formación del consentimiento (tema 7),
capacidad (tema 12) y formalidades (tema 16): hecha el 2026-12-03,
esperando la revisión de Laura.** 124 preguntas en la base I-III, sin
publicar y en Revisar: `aj-aplic-203` a `233` (`lote_aplic9.py`),
`aj-det-204` a `234` (`lote_det9.py`), `aj-just-201` a `231`
(`lote_just9.py`) y `aj-mc-205` a `235` (`lote_mc10.py`). 31 por tipo:
ningún subtema llega a 10 exámenes, así que 2 por tipo, y 1 en los tres muy
chicos (seriedad, voluntad en los unilaterales y concepto de
consentimiento, concepto y clases de formalidades). Índice:
`DERECHO LIBRE/Informes/Informe_AJ_tanda9_Voluntad_capacidad_formalidades.html`,
con los cuatro informes y 10 a 13 "Qué revisar" en cada uno (46 en total;
la lista está en `informe_tanda9.py`). En cada tipo se evitó lo que ya
preguntaron Nulidad (sanción de los actos de los incapaces, disipador con
y sin interdicción, habilitante omitida) y la tanda 8 (sanción de la
solemnidad de existencia, solemnidad voluntaria). Sin FAGGELLA ni SALEILLES
(extranjeros), sin el Código alemán del autocontrato, sin números de ley ni
artículos de otra materia como palabras clave; la derogación del art. 105
para los actos de consumo va como discutida. MC: correcta 8/8/7/8, la más
larga en 7 de 31 y la más corta en 6, tres en negativo (`aj-mc-206`, `220`,
`227`). **Controles nuevos (guardados en el repo, para las próximas
tandas):** `revisar_casos.py lote_x` compara los nombres de los casos con
todo el manual (encontró 21, cambiados antes de subir) y las frases de 5
palabras compartidas; `prueba_respuestas.py pruebas_tanda9` (y `_det`,
`_just`) corre la prueba propia (respuesta correcta en palabras propias
aprueba, equivocada no; cambió una docena de palabras clave);
`correr_con_timeout.py subir_eval.py lote_x [--subir]` evita que la carga
se cuelgue, y `parchar_casos.py lote_x <primer número> <ids>` parcha caso y
enunciado por id antes de `--actualizar`. Una revisión final de los hechos
(no solo de los nombres) cambió seis casos ya cargados (`aj-aplic-221`,
`229`, `aj-mc-205`, `206`, `227`, `231`): se parecían a un ejemplo del manual
o usaban una nave, que tiene régimen propio fuera del manual. **Control
para las próximas tandas:** comparar los hechos de cada caso con los
ejemplos del manual, no solo los nombres.
**Tanda 10, Efectos del acto (tema 17), inexistencia (tema 19), efectos de
la nulidad y conversión (tema 22) y simulación (tema 24): hecha el
2026-12-03, esperando la revisión de Laura.** 108 preguntas, sin publicar y
en Revisar (efectos del acto en la base I-III; el resto en la IV-VI):
`aj-aplic-234` a `260` (`lote_aplic10.py`), `aj-det-235` a `261`
(`lote_det10.py`), `aj-just-232` a `258` (`lote_just10.py`) y `aj-mc-236` a
`262` (`lote_mc11.py`). 27 por tipo: ningún subtema llega a 10 exámenes, así
que 2 por tipo, y 1 en las generalidades de los efectos (III.1), que la
tanda 7 ya cubrió como elementos de la naturaleza. Índice:
`DERECHO LIBRE/Informes/Informe_AJ_tanda10_Efectos_inexistencia_simulacion.html`,
con los cuatro informes y 42 "Qué revisar" (lista en `informe_tanda10.py`).
Decisiones: la estipulación a favor de otro y la promesa de hecho ajeno solo
como "¿es excepción al efecto relativo?" (su régimen va en la tanda 11 con
la representación); no se repiten la prescripción de la acción de nulidad,
el art. 1468, la falta de causa del simulado ni el fraude frente a la
simulación; sin ZACHARIAE, COVIELLO, STOLFI, FERRARA ni JOSSERAND; CLARO
SOLAR, ALESSANDRI y VIAL nunca como única palabra clave; discutidos como
tales (inexistencia en el Código, conversión sin norma, art. 1444, sanción
de la simulación absoluta, acción autónoma). MC: correcta 7/7/6/7, la más
larga en 8 y la más corta en 6 de 27; tres "al revés" (`aj-mc-237`, `243`,
`251`). Prueba propia en `pruebas_tanda10.py` y `pruebas_tanda10_dj.py`.
Antes de subir se cambiaron dos casos parecidos a ejemplos del manual (venta
simulada a un pariente, reventa por prestanombre). **Control nuevo:**
`revisar_nombres_respuesta.py lote_x` busca nombres de la respuesta que no
están en el caso; encontró cuatro restos de cambios de nombre en la tanda 9
(`aj-aplic-203`, `204`, `222`, `232`), corregidos en Airtable con
`--actualizar`. Correrlo en cada tanda junto a `revisar_casos.py`.
**Siguiente: tanda 11** (inoponibilidad, otras causales de ineficacia y
representación, incluido el régimen de la estipulación a favor de otro y la
promesa de hecho ajeno). Próximos ids: `aj-aplic-261`, `aj-det-262`,
`aj-just-259`, `aj-mc-263`; el lote MC será `lote_mc12.py`.
4. ~~Error (tema 9)~~ (tanda 3), ~~Causa~~ (tanda 4), ~~Objeto~~ (tanda 5),
   ~~Dolo, fuerza y lesión~~ (tanda 6), ~~Cap. I y modalidades~~ (tanda 7) y
   ~~Clasificaciones y fraude a la ley~~ (tanda 8), ~~Voluntad,
   consentimiento, capacidad y formalidades~~ (tanda 9) y ~~Efectos del
   acto, inexistencia, efectos de la nulidad y simulación~~ (tanda 10)
   hechos. Sigue el calendario de tandas de arriba.

**Pendiente técnico resuelto:** el 2026-11-27 `tablero_cobertura_aj.py`
falló porque el dominio de Supabase no resolvía; el 2026-11-28 volvió a
correr sin problemas. Detalle del método más abajo.

**Flashcards de AJ: terminadas, revisadas y publicadas (2026-10-09).**
291 en Airtable y en la app (Supabase, `materia = acto_juridico`), los
132 subtemas cubiertos.
- **Revisión contra el manual** (2026-10-09): las 291 se leyeron una por
  una contra el manual actual, con los criterios de `digesto-revision` y
  la regla anti-alucinación de `docs/prompts-practica/nucleo.md`. Ningún
  artículo, autor ni fallo inventado, nada fuera de la materia. 14
  correcciones (2 de fondo: `aj-fc-248`, el tope de diez años es del art.
  1692 inc. final y no del 2520 inc. 2°; `aj-fc-156`, cita del art. 1467
  cortada; 5 de precisión y 7 de forma), aprobadas por Laura con un ajuste
  (`005`: "prenda civil") y aplicadas con
  `scripts/practica_aj/aplicar_correcciones.py`, que también actualizó los
  `lote_fcN.py`. Detalle en `correcciones_revision.py` y en
  `DERECHO LIBRE/Informes/Informe_AJ_revision_flashcards.html`.
- **Redundancia entre tarjetas:** Laura decidió no revisarla.
- **Publicación** (2026-10-09): `publicado` y `Revision_status =
  Verificado` en las 291 (`scripts/practica_aj/publicar_fc.py`), y sync a
  Supabase. El sync (`scripts/sync_airtable_supabase.py`) **se corre
  desde el repo principal**, porque busca el `.env` en su raíz. Ese sync
  subió además 12 Flashcards de Responsabilidad que ya estaban publicadas
  en Airtable y faltaban en Supabase.

**Lo que sigue: Evaluación. Método decidido por Laura el 2026-10-09:**
- **Tablero propio de Evaluación:**
  `DERECHO LIBRE/Informes/Informe_AJ_cobertura_evaluacion.html`, que se
  genera con el mismo `python3 scripts/tablero_cobertura_aj.py`. Muestra
  los 4 tipos (Aplicación, Detección de error, Justificación,
  Discriminación MC) por tema y subtema, separando publicadas y borrador,
  con los temas **ordenados por relevancia**. Ese orden es el orden de
  trabajo: 1° Nulidad (tema 20), 2° Error (9), 3° Causa (15), 4° Objeto
  (13), 5° Objeto ilícito (14), 6° Dolo (10), y así.
- **Se trabaja tema por tema y, dentro del tema, tipo por tipo:** primero
  Aplicación de todos los subtemas del tema, luego Detección de error,
  luego Justificación, luego Discriminación MC. Terminados los 4 tipos se
  pasa al tema siguiente. Cada tanda (un tipo de un tema) lleva el control
  anti-alucinación y su informe de revisión.
- **Cantidad (Laura, 2026-10-10, sube desde la opción B del 2026-10-09):**
  **cuatro preguntas por tipo** en los subtemas que aparecen en **10 o más
  exámenes** (columna del tablero; son 23 de los 132) y **dos en el
  resto** (en los subtemas chicos, con 1 basta: entre los 4 tipos, las
  Flashcards y las Alternativas ya suman 5 o 6 preguntas por subtema),
  para que alcance a quien estudia solo esta materia. Es la regla
  de todas las materias (núcleo, "Cantidad de preguntas"). Es un techo: si
  un subtema no da para más sin repetir, o no da para el tipo (ej.
  terminología en Aplicación), se dice en el informe. Total estimado de
  AJ: ~310 por tipo, ~1.240 entre los 4.
- **Prompt:** el de Responsabilidad, `docs/prompts-practica/nucleo.md` +
  `{tipo}.md` + `elementos-clave.md`, con estas adaptaciones para AJ (que
  mandan sobre lo que digan esos archivos): cantidad según la regla de
  arriba (no "2-4 por eje entre los 4 tipos"); un tipo a la vez dentro de
  cada tema; destino la base de Evaluación del capítulo del tema (I-III o IV-VI;
  `subir_eval.py` la elige sola; el sync fuerza `materia = acto_juridico`); `subtema` con el nombre **exacto** del
  catálogo; y la entrega en el orden del núcleo dentro del informe.
- **Corrección flexible (obligatoria, Laura 2026-10-09):** las keywords se
  redactan para la corrección flexible de la app (palabras con
  significado cercanas, por raíz, en cualquier orden; no frases del
  manual). Reglas en `docs/prompts-practica/elementos-clave.md`. Para
  aprobar se exige el 75% (con 3 elementos, los 3); **con 2 de 3 la
  alumna recibe una repregunta** (la `pregunta` del elemento faltante) y
  una segunda pasada antes del veredicto final, decisión de Laura: no se
  baja el umbral. Por eso cada elemento necesita una repregunta que
  oriente sin regalar la respuesta. En el veredicto final está el botón
  "Lo dije con otras palabras", cuyos reclamos se revisan con
  `scripts/revisar_correcciones_evaluacion.py`.
- **Flujo de cada tanda** (scripts en `scripts/practica_aj/`):
  1. `python3 scripts/practica_aj/extraer.py` si cambió el manual.
  2. Leer la sección del tema en `generado/manual.txt`, y lo que ya existe
     de ese tipo (tablero), antes de redactar.
  3. Escribir `lote_<tipo>N.py` (formato de `lote_aplic1.py`: `TABLA`,
     `PREFIJO`, `ITEMS` con subtema, caso, enunciado, respuesta,
     elementos, artículos, objetivo y secciones de respaldo; e `INFORME`
     con puntos activados, cobertura por ítem, avisos y redundancia).
  4. `python3 scripts/practica_aj/subir_eval.py lote_<tipo>N`: revisa
     (artículos y autores en su sección de respaldo, guiones, 3-4
     elementos con 4-6 keywords de hasta 4 palabras con significado, que
     la corrección flexible no las encuentre ya en el caso, el enunciado
     ni la repregunta de su elemento, que la respuesta modelo obtenga
     todos los elementos con la corrección de la app, sin repetir lo
     cargado; avisa de las keywords de una sola palabra). Sin opciones
     solo revisa. Con `--subir` y cero problemas, carga sin publicar y en
     Revisar. **Con `--actualizar` escribe en Airtable** los ítems ya
     cargados (para corregirlos), así que no usarlo para solo revisar.
  5. `python3 scripts/practica_aj/informe_eval.py lote_<tipo>N` y abrir el
     informe; `python3 scripts/tablero_cobertura_aj.py`.
  6. Ojo con los puntos discutidos del manual: no darlos por zanjados. Ej.:
     la **compraventa** de cosa embargada es válida para la Corte Suprema
     (tesis de Velasco, II.C.4.3); los casos atacan la **tradición**.
- **Tanda 1 (2026-10-09): Nulidad, Aplicación.** 17 preguntas,
  `aj-aplic-004` a `020` (`lote_aplic1.py`), en Airtable sin publicar y en
  Revisar. Informe: `DERECHO LIBRE/Informes/Informe_AJ_aplic1.html`.
  **Revisada por Laura (2026-10-09): bien.** El subtema de terminología se
  cubrió solo con la regla general (la terminología no da para
  Aplicación). Después, al pasar a la corrección flexible, se ajustaron en
  Airtable las keywords y repreguntas de 13 de las 17 (keywords que ya
  estaban en el caso, repreguntas que regalaban la respuesta, palabras
  sueltas muy generales); el contenido jurídico no cambió. Siguen sin
  publicar: se publican junto con el resto de Nulidad.
- **Tanda 2 (2026-10-10): Nulidad, Aplicación, completa.** 13 preguntas,
  `aj-aplic-021` a `033` (`lote_aplic2.py`), en Airtable sin publicar y
  en Revisar. Informe: `DERECHO LIBRE/Informes/Informe_AJ_aplic2.html`.
  **Revisada y aprobada por Laura (2026-10-10).** Nulidad · Aplicación queda
  en 30: 4 en cinco de los seis subtemas importantes, **3 en "quiénes
  pueden alegar la nulidad relativa"** (una cuarta repetiría lo de la
  tanda 1; se dice en el informe), 2 en diferencias y en saneamiento de
  la absoluta, y 1 en los tres subtemas sin exámenes. Además del control
  de `subir_eval.py`, cada ítem se probó con una respuesta correcta en
  palabras propias (aprueba) y una equivocada con vocabulario del tema
  (no aprueba), y se verificaron las fechas. Fronteras respetadas: la
  ratificación de la relativa solo como "sanea o no" (sus requisitos son
  del tema 21) y sin la regla de que el art. 1692 no se extiende por
  analogía (tema 22).
- **Tanda 3 (2026-10-10): Nulidad, Detección de error, primera mitad.**
  17 preguntas, `aj-det-004` a `020` (`lote_det1.py`), en Airtable sin
  publicar y en Revisar. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_det1.html`. **Esperando la revisión
  de Laura.** Dos en cada subtema importante y una en los demás. La
  sección de Nulidad no tiene recuadros de Advertencia (la fuente que
  sugiere el prompt): los errores salen de las confusiones que el manual
  aclara. Prueba propia de este tipo, además de `subir_eval.py`: cada
  ítem aprueba con una respuesta correcta en palabras propias y **no
  obtiene ningún elemento si se copia como respuesta el párrafo
  equivocado del alumno** (la prueba se hizo con un script temporal;
  repetirla en la tanda 2). Ojo al redactar el párrafo: las keywords no
  pueden estar en él, así que el error se escribe con palabras distintas
  de las de la corrección.
- **Tanda 4 (2026-10-10): Nulidad, Detección de error, completa.** 13
  preguntas, `aj-det-021` a `033` (`lote_det2.py`), en Airtable sin
  publicar y en Revisar. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_det2.html`. **Esperando la revisión
  de Laura**, junto con la tanda 3. Hecha antes de esa revisión por
  decisión de Laura. Nulidad · Detección de error queda en 30: 4 en
  cinco de los seis subtemas importantes, **3 en "quiénes pueden alegar
  la nulidad relativa"** (una cuarta repetiría herederos o art. 1685 de
  la tanda 1; se dice en el informe), 2 en diferencias y en saneamiento
  de la absoluta, 1 en los tres sin exámenes. Ningún elemento repite uno
  de la tanda 1. Misma prueba propia que la tanda 3 (respuesta correcta
  en palabras propias aprueba las 13; el párrafo del alumno no obtiene
  ningún elemento en ninguna). Usa pasajes de otros capítulos cuando el
  subtema lo pide: II.C.4.3 (cosa embargada, 025), IV.A.4 (inexistencia,
  024), II.A.7 y II.A.5.3 (fuerza y error en la persona, 029 y 030).
- **Tanda 5 (2026-10-10): Nulidad, Justificación, primera mitad.** 17
  preguntas, `aj-just-004` a `020` (`lote_just1.py`), en Airtable sin
  publicar y en Revisar. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_just1.html`. **Por revisar.** Dos
  en cada subtema importante y una en los demás. Sin caso: todas piden
  fundamento, comparación o distinción. Prueba propia: por ítem, una
  respuesta correcta en palabras propias (aprueba las 17) y una
  equivocada con el vocabulario del tema (no aprueba ninguna; algunas
  obtienen 1 elemento, por el límite conocido de la corrección con las
  negaciones). Usa II.B.3 (capacidad, 016) e IV.A.4 (inexistencia, 011).
- **Tanda 6 (2026-11-27): Nulidad, Justificación, completa.** 10
  preguntas, `aj-just-021` a `030` (`lote_just2.py`), en Airtable sin
  publicar y en Revisar. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_just2.html`. **Revisada por Laura y
  corregida el 2026-11-27** (4 cambios, `Informe_AJ_cambios_just2.html`),
  **aprobada**. Primera tanda redactada con los
  criterios del 2026-11-26. Prueba propia más estricta que en las tandas
  anteriores: la respuesta equivocada **usa el vocabulario del tema**
  (nombra los términos correctos con la regla equivocada); así
  aparecieron palabras clave que dejaban pasar respuestas erradas
  (nombres de contratos de ejemplo, palabras sueltas como "grave",
  negaciones como "tampoco puede confirmarse"), y se corrigieron. Repetir
  esa prueba en todas las tandas. **Fronteras entre temas:** no preguntar
  en Nulidad lo que es materia de otro tema del catálogo (revisar
  `aj_temas_subtemas.json` antes de usar un pasaje de otro capítulo).
  `informe_eval.py` ahora muestra la lista `revisar` del lote como
  sección "Qué revisar".
- **Tanda 7 (2026-11-27): Nulidad, Discriminación MC, primera tanda.**
  16 preguntas, `aj-mc-004` a `019` (`lote_mc1.py`), en la base IV-VI,
  sin publicar y en Revisar. Informe:
  `DERECHO LIBRE/Informes/Informe_AJ_mc1.html`. **Aprobada por Laura
  (2026-11-28)** con sus cambios (006, 007 y 010) y los de la pasada
  (007, 008, 016 y 019). Primer lote de este tipo para Nulidad:
  `subir_eval.py` e `informe_eval.py` ahora aceptan `TABLA =
  'Discriminación MC'` (ítems con `opciones` de 4 pares texto/rationale y
  `correcta`; controles: una sola correcta marcada "CORRECTO.", las demás
  "Incorrecto.", y la opción más larga no más de un 30% sobre la más
  corta). Correcta repartida 4 en cada letra. **Regla nueva aplicada
  (revisión del asesor antes de subir):** la correcta nunca puede ser la
  única opción con su conclusión (tres "No" y un "Sí" se adivina por
  descarte); se cambia un distractor por la conclusión correcta con una
  razón equivocada.
- **Tanda 8 (2026-11-28): Nulidad, Discriminación MC, segunda y última
  tanda.** 9 preguntas, `aj-mc-020` a `028` (`lote_mc2.py`), sin publicar
  y en Revisar. Informe: `DERECHO LIBRE/Informes/Informe_AJ_mc2.html`.
  **Aprobada por Laura (2026-11-28)** con sus cambios (025, 026 y 028).
  Antes de subir,
  una revisión independiente encontró que todas las opciones del tipo
  "…, pero solo si…" eran incorrectas en las dos tandas (se aprende a
  descartarlas): se reescribieron, y la tanda 1 se actualizó con
  `--actualizar`. También se cambió una pregunta que repetía casi igual
  `aj-mc-014` (ahora 025 trata la absoluta que no opera de pleno derecho).
- **Tanda 9 (2026-11-28): Nulidad, Discriminación MC, tercera y última
  tanda.** 6 preguntas, `aj-mc-029` a `034` (`lote_mc3.py`), sin publicar
  y en Revisar. Informe: `DERECHO LIBRE/Informes/Informe_AJ_mc3.html`.
  **Aprobada por Laura sin cambios (2026-11-28).** Una revisión independiente antes de
  subir cambió tres cosas: se reemplazó una pregunta sobre la fuerza de un
  tercero (requisito de la fuerza, otro tema) por la ratificación como
  característica de la relativa (032, la primera de Nulidad en que la
  correcta es "Ninguna"); la cláusula de 029 pasó de acortar el plazo
  (punto que el manual no trata) a renunciar a la acción (art. 1469); y se
  quitó un "siempre" que solo aparecía en una opción incorrecta.
- **Nulidad publicada completa (2026-11-28).** Siguiente: tema Error
  (tema 9), los 4 tipos (ver "Siguiente paso exacto").
- **Alternativas, Memorice de definiciones y el borrador del Cap. I:**
  pendientes, ver "Por acordar".

Si más adelante hacen falta más Flashcards, el lote nuevo va en
`scripts/practica_aj/lote_fc11.py` con el mismo flujo (correr antes
`python3 scripts/tablero_cobertura_aj.py`; verificar, subir sin publicar,
informe, actualizar este archivo). Próximo id libre: `aj-fc-292`.

## Reglas y decisiones que no cambian

- **Criterios de la revisión de la tanda 4 (Laura, 2026-12-01):** en
  `docs/prompts-practica/nucleo.md`. En corto: ni autores extranjeros, ni
  roles, números de ley, artículos de otra materia o fechas como palabras
  clave; en Aplicación la afirmación la sostiene una parte, no un
  comentarista; historia solo la indispensable; ningún distractor de MC que
  se descarte sin saber derecho; el caso no regala la respuesta; cada fallo
  citado se anota en la base "Digesto · Jurisprudencia por revisar".
- **Tag de materia:** todo el contenido de AJ va con `materia =
  'acto_juridico'` (exacto, es lo que exige `perteneceAMateriaCivil` en
  `app/alternativas.html`). Para Evaluación y Flashcards lo fuerza el
  sync (`BASES_SOLO_PRACTICA` en `scripts/sync_airtable_supabase.py`); no
  usar el valor "Acto jurídico" de la tabla Temas, que la app no
  reconoce. La base de AJ no tiene `Preguntas_Evaluacion`, por eso no va
  en `PREGUNTAS_BASES`.
- **Memorice de definiciones:** texto copiado literal de la definición
  entre comillas del manual (sin la frase que la introduce), `articulo =
  ''`, id `aj-def-NNN`, y en `fuente` el autor si el manual lo nombra
  más la ubicación (ej. "Definición de acto jurídico de VIAL. Manual de
  Acto Jurídico, I.4"). `palabras_criticas` van como palabras sueltas
  (la app las compara palabra por palabra). Los grupos de
  `prioridad_ocultamiento` deben aparecer tal cual en el texto. Laura
  elige qué definiciones entran. Los **artículos** de ley siguen la regla
  de siempre: los manda Laura.
- **Ids:** `aj-aplic-NNN`, `aj-det-NNN`, `aj-just-NNN`, `aj-mc-NNN`,
  `aj-fc-NNN`, `aj-alt-NNN`, `aj-def-NNN`, correlativos. Próximos libres:
  `aj-aplic-261`, `aj-det-262`, `aj-just-259`, `aj-mc-263`, `aj-fc-292`,
  `aj-alt-013`, `aj-def-008`.
- **Todo entra sin publicar** y en Revisar; nunca se marca Verificado sin
  que Laura lo confirme.
- **Posición de la respuesta correcta repartida desde el principio.** Lote
  1: Alternativas con 3 en cada letra; Discriminación MC en A
  (`aj-mc-002`) y D (`aj-mc-003`); el anterior `aj-mc-001` está en C.
- **Distractores no adivinables por descarte.** `aj-alt-010` se reescribió
  por eso (antes sus distractores eran nombres de contratos). Tampoco por
  su conclusión: si tres opciones concluyen lo mismo y solo la correcta
  difiere, una de ellas se cambia por la conclusión correcta con una razón
  equivocada (2026-11-27, `lote_mc1.py`). Y por su forma: ninguna
  fórmula (como "…, pero solo si…") puede aparecer solo en opciones
  incorrectas (2026-11-28). Y la semi correcta (misma conclusión que la
  correcta) también cambia de letra: si siempre queda junto a la correcta,
  esa letra delata la conclusión (tanda 6, `lote_mc7.py` rota las opciones
  no correctas antes de `POSICION`; 2026-11-29).
- Cero guiones largos y cero comillas angulares en cualquier campo.
- **Figuras de otras materias en los casos (Laura, 2026-11-26):** la
  Práctica de AJ también la usa quien cursa AJ por primera vez, que aún
  no ha visto desahucio, juicio ejecutivo, mutuo o testamento. Si un caso
  usa una figura que no es de AJ, se nombra igual (para que la alumna
  aprenda el término) y se explica en una frase dentro del caso (qué es,
  no su régimen), sin regalar la respuesta. Aplicado en
  `aj-aplic-021` y `022`.
- **Corrección menos estricta (Laura, 2026-11-26):** se mantiene el tope
  de 6 palabras clave por elemento (subirlo arriesga aprobar casi
  cualquier cosa); los sinónimos que falten se agregan a medida que
  lleguen reclamos de "Lo dije con otras palabras". Al redactar, incluir
  las formas en que lo diría una alumna y los sinónimos de raíz distinta
  (idéntico/mismo, beneficia/aprovecha, solamente/solo), y que la pista
  no sea obvia. Revisar que cada elemento sea de verdad indispensable.
- **No exigir nombres de autores (Laura, 2026-11-26):** si el manual
  atribuye una opinión a un autor, la pregunta y los elementos la tratan
  como "una parte de la doctrina" o "algunos autores"; el nombre puede
  quedar como palabra clave alternativa, nunca como la única forma de
  obtener el elemento. Caso real: `aj-aplic-023` reprobaba a quien
  exponía las tres posturas sin nombrar a ALESSANDRI ni a LEÓN HURTADO.
- **No pedir lo que la pregunta ya da (Laura, 2026-11-26):** si el
  enunciado entrega el fundamento, los elementos piden solo lo que falta
  (`aj-just-011`). Y al revés: cada parte que el enunciado pregunta debe
  tener su elemento, o la alumna que la contesta no recibe puntaje
  (Laura, 2026-11-27: `aj-just-027`, `023` y `026`).
- **Cada tipo debe poder usarse solo (Laura, 2026-11-28):** una alumna
  puede practicar solo Discriminación MC (por cansancio, por no querer
  escribir), así que no se deja fuera una pregunta de un tipo porque su
  punto o su escenario ya esté en otro tipo. La redundancia se controla
  solo dentro del mismo tipo. El tope de cada tipo lo fija la regla de
  cantidad, no lo que ya cubren los demás.
- **Preguntas en negativo en Discriminación MC (Laura, 2026-11-29):** le
  gusta el formato ("¿cuál NO tiene objeto ilícito?", `aj-mc-110`) y pidió
  más desde la tanda 7, unas pocas por tanda. Pero la primera versión de la
  110 era obvia: hechos como "embargada sin consentimiento" o un "tribunal"
  entre comillas que ninguna ley reconoce se descartan sin saber derecho.
  **Regla:** todos los hechos del caso deben parecer actos corrientes y
  razonables (un precio, un pariente, una firma de conformidad); lo que los
  hace ilícitos o válidos tiene que saberlo la alumna, no leerse en la
  redacción. La 110 se rehízo así el 2026-11-29 (Inés, Pedro con la
  conformidad de la abuela, Gabriel y la ruleta, Rosa y el derecho de
  habitación) y se actualizó en Airtable.
- **Opciones "semi correctas" (Laura, 2026-11-28):** le gustan mucho las
  opciones que llegan a la conclusión correcta por un camino equivocado
  (`aj-mc-020`); seguir usándolas en Discriminación MC y Alternativas.
- **El caso da hechos, no calificaciones (Laura, 2026-11-28):** no poner
  en el caso o el enunciado la calificación jurídica que la alumna debe
  deducir ("injusta, grave y determinante", "error sustancial", "vicia de
  nulidad relativa", "mientras no exista sentencia" si el caso ya dice
  que nadie demandó). Se describen los hechos y la alumna califica.
- **Repreguntas sin trampa (Laura, 2026-11-27):** ninguna pista cuya
  respuesta correcta sea "nada" o "no" dicha al revés ("¿Qué impide...?"),
  ni que sugiera una regla equivocada; tampoco se agrega "nada" como
  palabra clave, porque aprobaría respuestas erradas (`aj-just-029`).
- **Revisión por muestra (Laura, 2026-11-26; proporción decidida el
  2026-11-27), con una regla que se ajusta sola:**
  - **3 de cada 5** preguntas (alrededor del 60%) cuando la tanda es de
    un **tipo nuevo**, de un **tema nuevo** o la **primera con criterios
    nuevos**.
  - **Bajar a 1 de cada 3** (alrededor del 30%) cuando la tanda anterior
    del mismo tipo y tema salió con **una corrección de fondo o menos**.
  - **Volver a 3 de cada 5** si en una tanda aparece un problema nuevo.
  - Discriminación MC tanda 3: 4 de 6 en "Qué revisar".
  - **Desde el 2026-11-28 (Laura): 1 de cada 3 por defecto en todos los
    temas**, porque los criterios de los 4 tipos ya quedaron fijados con
    Nulidad; lo que cambia de tema a tema es el contenido, que cubre el
    control contra el manual. Una tanda vuelve a 3 de cada 5 si aparece un
    problema nuevo.
  Claude elige cuáles: de todos los tipos de caso y dificultad, priorizando las que
  tocan puntos discutidos, figuras de otras materias, cálculos con fechas
  y elementos con más riesgo de corrección estricta. En el informe va la
  lista **"Qué revisar"** con el motivo de cada una. Con lo que encuentre
  se hace una pasada sistemática por toda la tanda y se le entrega un
  informe solo con los cambios (antes y después).
- Cada ítem tiene su cita de respaldo del manual; los artículos citados
  aparecen en ese pasaje.

## Cambios técnicos hechos para AJ (2026-10-07)

- `app/alternativas.html`: Evaluación filtra por materia Civil (antes se
  cortaba para todo lo que no fuera Responsabilidad); la insignia de
  materia muestra "Acto Jurídico" en vez de `acto_juridico`; Memorice
  reconoce las definiciones (`esMemoriceDefinicion()`), no pide número
  de artículo y su insignia dice "Memorice · Definición". Verificado en
  Chrome headless con datos de prueba (10 de 10 chequeos), incluido que
  Responsabilidad y los artículos siguen igual.
- `scripts/sync_airtable_supabase.py`: `BASES_SOLO_PRACTICA` con la base
  de AJ. Probado sin tocar producción (con datos falsos); el sync real
  todavía no se corrió.

## Cobertura del Capítulo I (detalle del lote 1)

Dentro del Cap. I quedan sin contenido I.8.5 (entre vivos y mortis causa)
y I.8.8 (puros y simples y sujetos a modalidad, que se desarrolla en el
Cap. VI). La tabla por subsección está en el informe del lote 1; la
cobertura por tema de todo el manual está en el tablero de arriba.

## Inventario del lote 1 (Cap. I)

| id | Tipo | Subtema | Pregunta |
|---|---|---|---|
| `aj-aplic-002` | Aplicación | Actos de administración y actos de disposición | Clasifique cada una de las tres gestiones según la distinción entre actos de administración y actos de... |
| `aj-aplic-003` | Aplicación | Elementos de la naturaleza y elementos accidentales | Clasifique, según la estructura del acto jurídico, el precio, el plazo para pagar la segunda cuota, la... |
| `aj-det-002` | Detección de error | Convención y contrato; acto unilateral y contrato unilateral | Identifique y corrija los errores de este razonamiento. |
| `aj-det-003` | Detección de error | Requisitos de existencia y de validez | Identifique y corrija los errores de este razonamiento. |
| `aj-just-002` | Justificación | Requisitos de existencia y de validez | ¿Puede un acto jurídico ser inexistente en el derecho chileno? Explique las dos posiciones doctrinales sobre... |
| `aj-just-003` | Justificación | Actos unilaterales, bilaterales y plurilaterales | ¿Por qué el testamento sigue siendo un acto jurídico unilateral, aunque el heredero deba aceptar después la... |
| `aj-mc-002` | Discriminación MC (correcta: A) | Actos unilaterales, bilaterales y plurilaterales | ¿Cómo se clasifica este acto según el número de partes cuya voluntad se requiere para que se forme? |
| `aj-mc-003` | Discriminación MC (correcta: D) | Actos a título gratuito y a título oneroso | ¿Cómo se clasifica este acto, atendiendo al beneficio que reciben las partes? |
| `aj-fc-007` | Flashcard (basica) | I.3 | ¿Qué es un hecho jurídico y en qué se diferencia de un simple hecho material? |
| `aj-fc-008` | Flashcard (intermedia) | I.4 | ¿Qué tres elementos se extraen de la definición de acto jurídico de VIAL? |
| `aj-fc-009` | Flashcard (avanzada) | I.4 | En el ejemplo del ladrón y el comprador, ¿qué distingue el efecto práctico del efecto jurídico? |
| `aj-fc-010` | Flashcard (intermedia) | I.4 c) | ¿Cuáles son las dos causas de los efectos de un acto jurídico? |
| `aj-fc-011` | Flashcard (intermedia) | I.5.2 | ¿Qué consecuencias prácticas se desprenden del principio de la autonomía de la voluntad? |
| `aj-fc-012` | Flashcard (intermedia) | I.5.3 | ¿Cuáles son los límites a la autonomía de la voluntad? |
| `aj-fc-013` | Flashcard (avanzada) | I.5.3 (iv) | ¿Cómo ha descrito la jurisprudencia el orden público? |
| `aj-fc-014` | Flashcard (basica) | I.6.2 | ¿Qué son los elementos de la naturaleza de un acto jurídico? Dé un ejemplo. |
| `aj-fc-015` | Flashcard (basica) | I.6.3 | ¿Qué son los elementos accidentales de un acto jurídico? |
| `aj-fc-016` | Flashcard (intermedia) | I.7.1 | Para la doctrina que distingue existencia y validez, ¿cuáles son los requisitos de existencia y cuáles los de... |
| `aj-fc-017` | Flashcard (intermedia) | I.8.1 (i) | ¿Cómo se subclasifican los actos jurídicos unilaterales? |
| `aj-fc-018` | Flashcard (basica) | I.8.1 (ii) | ¿Qué diferencia a una convención de un contrato? |
| `aj-fc-019` | Flashcard (intermedia) | I.8.2 | ¿Qué rol tiene la voluntad de las partes en los actos de familia, a diferencia de los patrimoniales? |
| `aj-fc-020` | Flashcard (intermedia) | I.8.9 | ¿Qué diferencia a un acto causal de uno abstracto? |
| `aj-fc-021` | Flashcard (intermedia) | I.8.11 | ¿Qué es un acto declarativo y por qué suele operar retroactivamente? |
| `aj-fc-022` | Flashcard (basica) | I.8.12 | ¿Qué diferencia a un acto de ejecución instantánea, uno de ejecución diferida y uno de tracto sucesivo? |
| `aj-alt-001` | Alternativa (correcta: B, nivel 2) | La teoría del acto jurídico en el Código Civil | ¿Cómo trata el Código Civil chileno la teoría general del acto jurídico? |
| `aj-alt-002` | Alternativa (correcta: D, nivel 2) | Los hechos jurídicos | Un delito civil, como el daño causado dolosamente a una cosa ajena, ¿es un acto jurídico? |
| `aj-alt-003` | Alternativa (correcta: C, nivel 4) | Concepto de acto jurídico | Respecto del propósito que debe perseguir la manifestación de voluntad en el acto jurídico, ¿qué sostiene... |
| `aj-alt-004` | Alternativa (correcta: B, nivel 2) | Consecuencias de la autonomía de la voluntad | Según el art. 12, ¿cuándo puede renunciarse un derecho? |
| `aj-alt-005` | Alternativa (correcta: A, nivel 3) | Limitaciones a la autonomía de la voluntad | En la compraventa de cosa ajena (art. 1815), ¿qué efecto tiene el acto respecto del verdadero dueño de la... |
| `aj-alt-006` | Alternativa (correcta: D, nivel 3) | Limitaciones a la autonomía de la voluntad | ¿Cómo describe la doctrina las buenas costumbres, como límite a la autonomía de la voluntad? |
| `aj-alt-007` | Alternativa (correcta: B, nivel 3) | Elementos o cosas accidentales | ¿Puede un elemento accidental afectar la existencia misma del acto jurídico, y no solo su eficacia? |
| `aj-alt-008` | Alternativa (correcta: C, nivel 3) | Actos solemnes y actos no solemnes | Si las partes pactan una solemnidad que la ley no exige (solemnidad voluntaria) y luego la omiten, ¿qué... |
| `aj-alt-009` | Alternativa (correcta: C, nivel 3) | Actos unilaterales, bilaterales y plurilaterales | ¿Desde qué momento se vuelve irrevocable un acto jurídico unilateral recepticio, como el ejercicio de una... |
| `aj-alt-010` | Alternativa (correcta: D, nivel 3) | Actos unilaterales, bilaterales y plurilaterales | ¿Cuál de las siguientes afirmaciones sobre convenciones y contratos es correcta? |
| `aj-alt-011` | Alternativa (correcta: A, nivel 3) | Actos principales y actos accesorios | ¿Puede un acto accesorio existir antes que el acto principal? |
| `aj-alt-012` | Alternativa (correcta: A, nivel 3) | Actos típicos y actos atípicos | ¿Qué decide que un acto jurídico sea típico o nominado? |
| `aj-def-001` | Memorice definición | Concepto de acto jurídico | I.4 |
| `aj-def-002` | Memorice definición | Concepto de consentimiento | II.A.3.2 |
| `aj-def-003` | Memorice definición | Concepto de dolo | II.A.6.1 |
| `aj-def-004` | Memorice definición | Concepto de fuerza | II.A.7.1 |
| `aj-def-005` | Memorice definición | Concepto de capacidad | II.B.1 |
| `aj-def-006` | Memorice definición | Concepto de objeto ilícito | II.C.4 |
| `aj-def-007` | Memorice definición | Concepto de nulidad | IV.B.1.2 |
