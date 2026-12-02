# Camino al beta de Digesto

> Este doc existe para no perder de vista, entre sesión y sesión, qué está
> hecho, qué falta hacer y qué falta decidir antes (y durante) del beta.
> Se actualiza in place cada sesión: si algo se resuelve, se borra de acá
> (no se deja tachado, queda igual en git). **Se mantiene deliberadamente
> corto** (reordenado el 2026-08-12: el detalle sesión a sesión que antes
> vivía acá se movió completo, sin resumir nada, a
> `docs/historial-2026-08.md` — ábrelo solo si necesitas el detalle fino de
> cómo se llegó a un estado). Última actualización: 2026-08-12.

## Beta en curso

5 alumnas tienen acceso desde el 2026-08-10 (`alumnas_autorizadas` en
Supabase). Al 2026-08-11 todavía no había actividad real de ninguna en las
tablas de uso (`memorice_intentos`, `flashcard_progreso`,
`tiempo_en_pagina`, `uso_ia_beta`, `interrogaciones_diarias`,
`justiniano_uso_diario`) — normal por lo reciente del acceso, no un bug.

## Hecho (funcionalidades ya en producción)

- Los 3 manuales de Responsabilidad (Contractual, Extracontractual,
  Precontractual): código + doctrina + jurisprudencia.
- Contenido de Práctica migrado de Airtable a Supabase (Flashcards,
  Preguntas_Evaluacion, Evaluación); Airtable sigue siendo donde Laura
  edita, Supabase es lo que sirve la app.
- Módulo Práctica unificado (`app/alternativas.html`): Evaluación,
  Flashcards, Alternativas, Memorice, con repetición espaciada y cuaderno
  de errores (autolimpiable, con botón "Reintentar pregunta").
- Interrogador IA v1 en producción (`app/interrogador.html` +
  `api/interrogador.js`), alcance Contractual + Extracontractual +
  Precontractual, con tope semanal (2 de práctica + 1 de examen). Detalle
  en `docs/interrogador.md`.
- JustinIAno, chat de dudas por materia (`app/justiniano.html` +
  `api/justiniano.js`), búsqueda vectorial (Voyage AI + pgvector).
- Login con Supabase, y Paywall Capa 1 (lista blanca `alumnas_autorizadas`,
  bloqueada también a nivel de Supabase, no solo en el API). Detalle en
  `docs/paywall.md`.
- Landing page (`index.html`) reescrita y fusionada a `main`.
- Registro de uso durante la beta: costo real en USD por respuesta de IA
  (`uso_ia_beta`) y tiempo en página (`tiempo_en_pagina`), ambos con RLS.
- Dashboard de Inicio y panel de Práctica rediseñados (2026-08-05).
- **REC (Contractual) y REP (Precontractual) llevados a su techo real de
  cobertura** (Evaluación/Flashcards/Alternativas, los 18 y 10 ejes reales
  respectivamente), y **REX (Extracontractual) con una segunda pasada de
  volumen completa sobre sus 25 ejes** (2026-08-04 a 2026-08-11). Mucho de
  este contenido nuevo sigue sin publicar, ver "Pendiente" abajo. Detalle
  ítem por ítem en `docs/historial-2026-08.md`.
- `docs/manuales/` (antes `docs/script_apuntes.md`, dividido el
  2026-09-28): formato, guía editorial y proceso para construir el
  manual de una materia nueva (piloto: Bienes), con el estándar de
  densidad de Contractual/Precontractual, ahora también aplicado a REX
  (ver "Manuales" abajo).

## Pendiente

**Corrección flexible de Evaluación (hecha el 2026-10-09, publicada:
la tabla y el código están en producción, comprobado el 2026-12-02):** corrección por palabras cercanas en vez de frase exacta,
botón "Lo dije con otras palabras" y registro para revisión por IA (ver
`docs/prompts-practica/elementos-clave.md`). Verificado en Chrome
headless con Supabase simulado. Para publicarlo, en este orden: (1) Laura
corre `scripts/supabase_schema_evaluacion_correcciones.sql` en el SQL
Editor de Supabase; (2) se fusiona la rama a `main` y Laura hace push
desde GitHub Desktop. Después: correr
`scripts/revisar_correcciones_evaluacion.py` cada cierto tiempo (por
definir) y revisar con la IA. Pendiente aparte: 39 ítems publicados
de Responsabilidad cuya propia respuesta modelo no aprueba
ni con la corrección flexible, por keywords mal elegidas.

**Contenido generado, sin publicar todavía (verificado en vivo contra
Airtable/Supabase el 2026-08-13, no solo este doc):** de ~950 registros
entre las 3 materias, **68 (≈7%)** siguen con `publicado=false` o en
estado "Revisar/Verificar" en Airtable (19 Flashcards Contractual, 16
Preguntas_Evaluacion Extracontractual, y el resto repartido entre
Aplicación/Detección de error/Justificación/Discriminación MC de las 3
materias). El resto ya está publicado y sincronizado en Supabase.
Confirmado con Laura (2026-08-13): esos 66 siguen genuinamente
pendientes de que ella los revise, no es que falte solo correr el sync.
Dos ítems puntuales necesitan decisión de Laura antes de publicar:
- `rc-just-028` (excluido de Supabase hoy pese a estar `publicado=true`,
  por su `Revision_status="Revisar"`) y `rc-just-032` (nuevo, sin
  publicar): el manual de Contractual se contradice a sí mismo sobre si
  CLARO SOLAR o ABELIUK defiende "ausencia de culpa basta como eximente"
  (línea ~1117/1134 dice una cosa, línea ~1618-1626/1643 la contraria, en
  `01_Responsabilidad_Contractual_Manual.html`). **2026-08-18: resuelto
  por la auditoría de cobertura** (`docs/auditoria_responsabilidad_contractual_2026-08-18.md`),
  cruzando ambos pasajes contra la fuente que ambos citan (Orrego,
  p.37-38): **la versión correcta es la del eje F** (ABELIUK sostiene que
  basta la ausencia de culpa, CLARO SOLAR exige el caso fortuito); la del
  eje E (línea ~1134) tiene los dos nombres invertidos. Falta que Laura
  confirme y se corrija el HTML (recomendación del audit: alinear el
  recuadro de E.4.3 con el de F.2, o fusionar ambos en uno solo).
- `hist-pre-mc-015` (Precontractual): contenido ya revisado y publicado
  (`Revision_status="Verificado"`), solo le falta el eje/tema asignado,
  genuinamente partido entre el eje B y el J (detalle en
  `docs/fase0_rep_clasificacion_2026-07-31.md`). No bloquea nada.

**Manuales:**
- **2026-08-18: nuevo paso obligatorio en el proceso de manuales**,
  hoy en `docs/manuales/auditoria.md` ("Auditoría de cobertura al
  terminar el manual"). Surgió porque Laura encontró a mano, revisando
  una pregunta de Airtable, dos temas reales de las fuentes (presunción
  de culpa grave en Boetsch p.75, y el debate sobre qué estatuto rige las
  obligaciones legales/cuasicontractuales en Orrego p.60) ausentes del
  manual de Contractual, algo que el chequeo de fidelidad tramo a tramo
  ya existente (sección 1.6) no podía detectar por construcción (mide
  fidelidad a la fuente usada, no si esa era la única fuente relevante).
  Ambos puntos ya están **agregados al manual de Contractual**
  (`01_Responsabilidad_Contractual_Manual.html`), verificados contra las
  fuentes, balance de etiquetas y cero guiones largos. Se abrió además
  `docs/auditoria_responsabilidad_contractual_2026-08-18.md` (mismo
  formato que la de Acto Jurídico), **completada el mismo día para los 8
  ejes** (7 con verificación de alta confianza, el eje D por muestreo
  dirigido, no lectura íntegra). Encontró, en total, **3 hallazgos más
  sin corregir todavía**: **el más importante, resuelve una contradicción
  interna que ya estaba anotada como pendiente más arriba** (Claro
  Solar/Abeliuk invertidos entre los ejes E y F, ver arriba); un
  argumento de Aedo mal ubicado en el eje H en vez del A; un debate
  doctrinal completo sobre la mora del acreedor, ausente del eje E. Fuera
  de esos 3 puntos, el manual resultó de **fidelidad muy alta** frente a
  sus 5 fuentes, sin contenido inventado en ningún tramo. El PDF de
  Contractual (`app/pdf/Responsabilidad_Contractual.pdf`) quedó
  desactualizado frente a los arreglos ya aplicados, no se regeneró a
  propósito (mismo criterio que Acto Jurídico, ver más abajo).
- Los 25 ejes de REX reformateados (2026-08-12) siguen **pendientes de
  revisión de Laura**, como todo el contenido jurídico de los manuales.
  Detalle de qué se agregó en cada eje en `docs/notas_reformato_rex.md`.
- Índice de los 3 manuales publicados: falta que liste también los
  subtemas de nivel 2 (`h3`, "N.M"), no solo los ejes. Pedido de Laura,
  2026-07-31. **2026-08-13: hecho en Extracontractual** (índice anidado
  letra/número/sub-número, ver `docs/pdf.md`); **falta todavía en
  Contractual y Precontractual** (mismo patrón, se puede repetir el mismo
  proceso). De paso se encontró y corrigió en REX un bug de página en
  blanco en el PDF (doble salto de página entre índice y materia) que
  **sigue presente en los otros 2 manuales** (`01_...Contractual...html` y
  `03_...Precontractual...html` tienen la misma regla
  `.toc{page-break-after:always}` que lo causa) — corregir junto con el
  índice anidado cuando se retome.
- Checkpoints de comprensión lectora del manual de Precontractual
  (preguntas/keywords en `app/manuales.html`): son borrador de Claude, sin
  la revisión de Laura todavía.
- **Bienes: siguiente manual a actualizar con el método nuevo** (Acto
  Jurídico terminado el 2026-10-07). Lo revisado antes (I a IV, V.1 a
  V.4.B) fue solo por fidelidad y vuelve a pasar por el método
  completo. **Empezar por `docs/manuales/estado_bienes.md`**, que obliga
  a leer `docs/manuales/lecciones-acto-juridico.md`. Existen además 3 bases de
  Airtable de Bienes (Hasta Tradición / Posesión / Prescripción y Otros),
  recién creadas y vacías, sin conectar a Supabase; el filtro de Bienes
  sigue `disabled` en la app.
- Materias nuevas restantes (Contratos, Familia, Sucesorio, Procesal,
  Penal, Constitucional, Administrativo): en stand by, sin contenido ni
  filtro habilitado. Acto Jurídico ya dio su primer paso real, ver el
  punto de abajo.
  **2026-08-12: Acto Jurídico habilitado en el módulo de Práctica.** 40
  artículos de Memorice cargados en Supabase (`scripts/memorice_acto_juridico_2026-08.sql`
  y `scripts/memorice_acto_juridico_2026-08_paso2_updates.sql`, corridos y
  confirmados). Antes de esto, el filtro de Materia a nivel Civil
  (`MATERIAS_CIVIL` en `app/alternativas.html`) estaba `disabled:true` y,
  aunque se hubiera habilitado, no llegaba a filtrar los datos: solo el
  Área dentro de Responsabilidad lo hacía. Se agregó `perteneceAMateriaCivil()`
  y se conectó en los 5 modelos (Evaluación, Alternativas, Memorice,
  Flashcards, Errores), verificado con 22 casos de prueba en Node contra el
  código real (compatibilidad retroactiva de Responsabilidad incluida).
  Evaluación, Alternativas y Flashcards de Acto Jurídico siguen sin
  contenido propio todavía, el filtro ya queda listo para cuando se cargue.
  El resto de las materias nuevas (Bienes, etc.) puede seguir el mismo
  camino sin más cambios de código, solo cargar su contenido y sacarles el
  `disabled` en `MATERIAS_CIVIL`.
  **2026-09-28: creada la base de Airtable `Digesto Acto Jurídico`**
  (`appBDWY3eCXgxBGpL`), mismo esquema que las bases de Bienes (Temas,
  Flashcards, Aplicación, Detección de error, Justificación, Discriminación
  MC; sin `Preguntas_Evaluacion`, que es solo para materias que ya
  alimentan el Interrogador). Recién creada y vacía, sin contenido ni
  conectar a Supabase todavía, igual que las 3 bases de Bienes.
  **2026-10-07: conectada a la app** (sin correr todavía el sync real):
  `scripts/sync_airtable_supabase.py` lee la base desde
  `BASES_SOLO_PRACTICA` (Flashcards + Evaluación, no Preguntas_Evaluacion)
  y fuerza `materia='acto_juridico'`; `app/alternativas.html` ya filtra
  Evaluación por materia Civil (antes la cortaba para todo lo que no
  fuera Responsabilidad). Bienes puede usar el mismo dict cuando toque.
  **Contenido de Práctica de AJ (preguntas):** estado vivo por capítulo,
  dónde está cada cosa, herramientas, orden de pasos para publicar y
  decisiones pendientes en `docs/preguntas-acto-juridico.md`. Al
  2026-10-07: 194 Flashcards en Airtable (todos los subtemas de los temas
  1 a 19 cubiertos; sigue la nulidad), 12 de Evaluación y SQL sin correr
  de 12 Alternativas y 7 definiciones de Memorice; todo sin publicar y
  pendiente de revisión de Laura. **Antes de publicar cualquier pregunta
  de AJ hay que desplegar el cambio de `app/alternativas.html`** (detalle
  en ese doc).
- **2026-08-12: manual de Acto Jurídico (`04_Acto_Juridico_Manual.html`)
  terminado y su PDF generado** (`app/pdf/Acto_Juridico.pdf`, 21 ejes A-U),
  a partir del libro completo de Boetsch más 3 fuentes secundarias (Bozzo
  e Ibarra, Causa Domínguez y Boetsch, cuadro comparativo de ineficacia).
  **Actualizado 2026-08-19: además auditado y reparado por completo**, en
  tres pasadas sucesivas, en la rama `worktree-auditoria-acto-juridico`
  (detalle en `docs/incidente_compresion_manuales.md`, sección "Fase 1").
  PDF regenerado (134 páginas). **2026-09-15: confirmado en vivo que la
  rama ya está fusionada a `main`** (`git diff main
  worktree-auditoria-acto-juridico -- 04_Acto_Juridico_Manual.html` sin
  diferencias; los commits de Fase B y del eje Q aparecen directo en
  `git log main`) — el doc decía "pendiente de que Laura mergee", estaba
  desactualizado, no hace falta ese paso. Sigue pendiente que Laura
  revise el contenido. Lo que sí sigue sin hacer, confirmado también hoy:
  **no está enlazado en `app/manuales.html`** (`grep` sin resultados):
  falta agregarle su objeto `civil_N` (título, `sourceFile`, `pdfFile`,
  `cpInsertBefore` por eje, y los checkpoints de comprensión lectora con
  keywords, uno por eje, al estilo de los otros 3 manuales) una vez que
  Laura dé el visto bueno al contenido.
- **RESUELTO (2026-08-07, fusionado a `main` 2026-08-20): el bloque de
  manual completo del cierre del Interrogador no usaba caché.**
  `api/interrogador.js` permite hasta `MAX_MENSAJES` mensajes por
  interrogación. Si una alumna seguía escribiendo después del cierre
  normal (el umbral varía según duración: 12/24/40 mensajes para
  5/15/30 min), cada mensaje que seguía pasaba por `respaldoDeCierre`,
  que recargaba el manual COMPLETO de la materia (hasta ~159.000 tokens
  en Extracontractual, el más grande) fresco, sin `cache_control`, en
  cada turno -- a diferencia del resto del sistema, que sí cachea. En
  ese escenario (raro, pero sin techo de costo) una sola interrogación
  podía llegar a ~US$11,50 en modo Examen o ~US$6,20 en modo Práctica,
  muy por encima del costo normal de una sesión (~US$1,90 / ~US$0,95).
  **Arreglo aplicado:** `elegirContenidoDelTurno`/`respaldoDeCierre`
  ahora devuelven `{ text, cacheable }`, y el bloque del `system` que
  arma la llamada principal agrega `cache_control: {type: 'ephemeral',
  ttl: '1h'}` cuando `cacheable` es true -- cubre tanto `respaldoDeCierre`
  como el fallback "no estoy seguro"/error del router en un turno normal
  (mismo defecto, mismo arreglo). Precisiones importantes:
  - **No se comparte entre alumnas**: el bloque de muestra de preguntas
    varía por `sessionId`, así que el prefijo cacheado completo es
    distinto por sesión. El ahorro es turno a turno dentro de la MISMA
    sesión, no entre alumnas.
  - El caso normal (sesión que termina justo en el cierre, sin mensajes
    extra) ahora paga un cache-write (~2x el precio base de ese bloque)
    en vez de una lectura simple. El punto de equilibrio está en ~2
    mensajes extra pasado el cierre; de ahí en adelante el arreglo gana
    con margen amplio.
  - **Esto acota la cola, no la elimina**: `MAX_MENSAJES` contra un
    umbral de cierre de 12 (sesión de 5 min) sigue permitiendo turnos
    extra tras el cierre, ahora todos a precio de lectura de caché en
    vez de precio completo. Cortar la sesión de verdad en el umbral de
    cierre sigue siendo un arreglo complementario si Laura quiere un
    techo más duro.
  - Verificado con `node --check`, sin correr una interrogación real de
    punta a punta contra la API (pendiente si se quiere confirmar
    `cache_creation_input_tokens`/`cache_read_input_tokens` en vivo).

**Producto / app:**
- **2026-08-13/14: tabla `practica_intentos` creada y corrida en
  Supabase por Laura**, mismo patrón que `memorice_intentos`: un
  registro por cada intento de Evaluación/Alternativas, log de solo
  inserción. Conectada en `app/alternativas.html`
  (`registrarIntentoPractica`, junto a `registrarError` en los 3 puntos
  donde se resuelve una pregunta).
- **2026-08-14: dashboard conectado a datos reales**
  (`app/dashboard.html`, función `cargarStatsDashboard`). Lee
  `practica_intentos` + `memorice_intentos` + `flashcard_progreso` y
  muestra dos tarjetas nuevas cuando hay actividad histórica: "% de
  acierto hoy" (promedio ponderado de los 4 modelos, huso de Chile) y
  "racha" (días consecutivos con al menos un intento en cualquier
  modelo, definición acordada con Laura). Reemplaza el placeholder "sin
  datos" y la racha mockeada (antes fija en 5) cuando corresponde.
  **Limitación conocida:** `flashcard_progreso` es upsert por tarjeta
  (guarda solo la última revisión, no un historial completo), así que
  puede subestimar días viejos de racha si las mismas tarjetas se
  repasaron varias veces sin tocar tarjetas nuevas. Verificado en
  Chrome headless (Supabase bloqueado e interceptado vía CDP, 3
  escenarios: con actividad hoy y racha de 3 días, sin actividad nunca,
  y con racha viva pero sin intentos hoy): los 3 dan los números y la
  visibilidad de tarjetas esperados, cero excepciones de JS. Falta
  todavía la verificación visual real con una alumna beta (colores,
  layout en mobile).
- **2026-08-14: dropdown "Modelo" de Práctica en iPhone Safari,
  resuelto y confirmado por Laura.** Dos arreglos fallidos
  (`stopPropagation` sobre el menú custom) antes de reemplazar el menú
  propio de Materia/Modelo/Subtipo/Área/Método por un `<select>` nativo
  por filtro (función `ddCell` en `app/alternativas.html`): el picker de
  iOS/Android maneja abrir/cerrar y el toque de cada opción, ese bug de
  raíz deja de ser posible. El control cerrado mantiene el mismo diseño
  (box y flecha) vía `appearance:none`; la lista abierta la dibuja el
  sistema operativo. **Laura confirmó que ya funciona en su iPhone.**
- **2026-08-14: racha de Práctica corregida (bug real, no de UX).** Al
  conectar la racha real del status-row de Práctica (antes mockeada en
  5) se duplicó la lógica de `app/dashboard.html` pero sin el filtro de
  `abandono` en `memorice_intentos` -- una sesión de Memorice cerrada a
  medias contaba como "día con actividad". Laura reportó una racha de 2
  que no se condecía con lo que había hecho; confirmado contra sus
  datos reales en Supabase (fila del 13-08 con `abandono=true`) y
  corregido: con el filtro, sus datos dan racha=1, verificado
  reproduciendo el cálculo con sus filas reales antes de subir el fix.
- Reconectar el link "Progreso" del menú con la sección de progreso del
  dashboard (se perdió al unificar el menú global).
- Agrupar el cuaderno de errores por tipo de pregunta (hoy es una lista
  plana por fecha).
- Correo `admin@digesto.cl`: falta que Laura cree la cuenta de Google
  Workspace (necesita su método de pago); después se agregan los DNS en
  Vercel.
- **Precios de venta ya definidos por Laura (2026-08-07), ver
  `docs/pricing/planes-y-precios.md` — pero todavía sin cargar en la
  landing.** Las 3 tarjetas de la sección Precios de `index.html` siguen
  mostrando "Por definir" (verificado 2026-08-20); falta reemplazar esos
  montos por los reales. Ojo: dos de los tres planes incluyen Justiniano,
  que no está construido todavía (ver `docs/interrogador.md`) — decidir
  si se publica el precio antes de que exista esa pieza.
- Memoria entre sesiones del Interrogador: código fusionado a `main`
  (commit `4d80743`) y SQL corrido en producción (verificado en vivo
  2026-08-14: existe `interrogador_memoria`, y `interrogaciones_diarias`
  ya tiene `materia`/`historial`). El doc decía que faltaba esto, estaba
  desactualizado. **Lo que sí sigue pendiente**, según
  `docs/interrogador.md`: probarla con una interrogación real (gasto
  real) en dos sesiones seguidas de la misma materia, para confirmar que
  la comisión varía las preguntas y prioriza los temas débiles -- solo
  verificado con datos simulados hasta ahora.
- **2026-08-20: fusionado a `main` el arreglo de encabezado de los PDF**
  (worktree `pdf-header-fix`, había quedado sin fusionar a propósito para
  juntarlo con otro arreglo de PDF pendiente). `Responsabilidad_Contractual.pdf`
  y `Responsabilidad_Extracontractual.pdf` regenerados y verificados
  (portada sin encabezado, "DIGESTO + título + Examen de grado" sin el
  nombre de Laura desde la página 2). **Ojo:** el bug de índice
  anidado/página en blanco de Contractual y Precontractual (ver más
  arriba, "Índice de los 3 manuales") sigue sin corregir, así que estos
  2 PDFs van a necesitar regenerarse de nuevo cuando se resuelva.

**JustinIAno / Interrogador, pendientes heredados sin fecha reciente:**
falta agregar la tarjeta de pago a la cuenta de Voyage AI (a propósito
pospuesto, el límite gratuito no afecta el uso normal todavía, pero hay
que hacerlo antes de que las alumnas usen JustinIAno en volumen); no está
confirmado si `VOYAGE_API_KEY` ya tomó efecto en producción; y el
"self-answering" del Interrogador (la IA a veces se respondía sola su
propia pregunta, reportado hace varias sesiones) sigue sin confirmación
concluyente de si sigue pasando.

**Contenido, tareas sueltas menores:** normalizar el campo `materia` de
las preguntas nuevas de Contractual (cosmético); terminar de linkear a
`Temas` el contenido viejo de Contractual/Precontractual; verificar contra
leychile.cl directo (no un espejo) 2 artículos de Código de Comercio;
completar la revisión de fondo de Evaluación de Precontractual
(Justificación/Detección de error/Aplicación); borrar las 8 bases de
Airtable sueltas de un diseño descartado; confirmar con otra interrogación
real si la corrección de la IA es dura o inconsistente. Detalle de cada
una en `docs/historial-2026-08.md`.

## Por determinar (decisiones de Laura, no son solo "hacer")

- Si los ítems transversales de Evaluación/Alternativas deberían verse
  también al filtrar una sola área, no solo bajo "Todas".
- Si el hueco de los PDF públicos (ver abajo, "fuera de alcance") es
  aceptable para este beta o si conviene adelantar algo de la Capa 2 del
  paywall.

## Fuera de alcance del beta a propósito (no confundir con pendiente)

- Botones de "Modo lectura" en Manuales, naming poco claro: revisar
  después del beta.
- Panel propio para revisar `evaluacion_reportes`/`respuestas_reportadas`
  (hoy hay que entrar a Supabase directo): definir cuando haya volumen
  real de reportes.
- Paywall Capas 2 (PDF privados con URL firmada) y 3 (pasarela de pago).
  **Ojo:** mientras no esté la Capa 2, los PDF de los manuales son
  públicos por link directo aunque la Capa 1 esté activa. Decisión
  consciente, no un descuido.
- Modo transversal del Interrogador (todas las materias juntas) e
  interrogación oral (voz).
- Justiniano como persona unificadora (interrogación oral + Chat IA +
  ayuda inline + chat de dudas generales en un solo asistente): idea
  definida, nada construido, detalle en `docs/interrogador.md`.
- Cobertura completa (no solo "al techo actual") de Evaluación en todos
  los temas/subtemas, con volumen bastante mayor: meta post-beta, ver
  `.claude/skills/generar-evaluacion/SKILL.md` sección 5.
- Gamificación (`docs/gamificacion.md`): sin priorizar.
- **Casos para resolver** (estilo FIGUEROA YÁÑEZ, *Curso de Derecho
  Civil*, t. II: un caso inventado con preguntas encadenadas): Laura los
  quiere, pero **aparte de los manuales** y **después de que Digesto
  esté en línea** (decisión 2026-10-06). Primero se terminan los
  manuales. Hay un caso piloto ya redactado (la Coni y la suegra, error
  de derecho y pago de lo no debido) en la sección 6 de
  `docs/actualizacion_acto_juridico_II-A4-A5-1-2_2026-10-06.md`; los
  casos de Figueroa no se copian (ejemplos propios y derechos de autor).
- `scripts/sync_airtable_supabase.py` nunca borra en Supabase lo que se
  borra en Airtable: conocido, no bloquea nada mientras no se vuelva a
  borrar contenido ya sincronizado.
