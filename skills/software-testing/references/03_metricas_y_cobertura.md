# Métricas, cobertura y evaluación de evidencia de testing

**Identificador:** DOC-03 · **Versión:** 1.0 · **Fecha:** 2026-12-27  
**Ámbito:** diseño, ejecución, calidad de evidencias, calidad no funcional, evaluación probabilística y automatización.  
**Fundamento:** S01–S07, S11–S14, S16, S20, S23–S29 de [DOC-00](00_indice_fuentes.md). Las definiciones siguientes fijan convenciones operativas propias; no constituyen una transcripción de requisitos ISO ni definiciones universales para todas las herramientas. Los umbrales se acuerdan por producto, riesgo y contexto.

## Índice rápido

- 1. Contrato de medición y reglas generales
- 2. Cobertura de requisitos, diseño y estructura
- 3. Eficacia de pruebas y cobertura de técnicas avanzadas
- 4. Progreso, calidad de resultados, trazabilidad y defectos
- 5. Rendimiento, resiliencia y operación
- 6. Seguridad, accesibilidad y experiencia
- 7. Rigor estadístico, datos y sistemas de IA
- 8. Automatización, coste y cambios
- 9. Selección de métricas y criterios de salida

## 1. Contrato de medición y reglas generales

Una medida es interpretable solo si identifica objeto, objetivo, unidad, población, fuente, periodo, alcance y criterio de cómputo. Por cada métrica usada registrar:

| Campo | Especificación |
|---|---|
| ID y nombre | Mxx + versión de definición |
| Objetivo | Pregunta que responde y decisión asociada |
| Universo y alcance | Requisitos, código, casos, riesgos, peticiones, usuarios o dataset elegibles; versión y entorno |
| Numerador y denominador | Conjuntos únicos, exclusiones y criterios de inclusión |
| Fuente y método | Instrumentación, evidencia, consulta, herramienta/config, muestreo y transformaciones |
| Periodo y unidad | Release/cohorte, intervalo, segundos, recuento, porcentaje, etc. |
| Baseline/objetivo | Comparación de universos equivalentes, umbral y justificación contextual |
| Incertidumbre | Datos faltantes, censura, error, sesgo, representatividad, intervalo si procede |
| Resultado y acción | Valor, interpretación técnica, riesgos y responsable |

Notación: `|A|` es cardinalidad del conjunto A; `pct(a,b)=100*a/b` si b>0. **Denominador cero → N/A**, no 0% ni 100%. Si faltan datos → desconocido/no medido, no cero. Redondear al presentar y conservar valores absolutos.

Para cualquier criterio de cobertura con universo U fijado y conjunto C de elementos únicos cubiertos, `Cobertura = pct(|C ∩ U|, |U|)`. Diferenciar tres estados:
- **Diseñada:** existe caso/oráculo trazable que ejercitaría el elemento.
- **Ejercitada:** ejecución observada válida alcanzó el elemento, aunque alguna aserción fallase.
- **Satisfecha/verificada:** ejecución verificó el resultado con oráculo válido y cumplió el criterio. Una falla detectada aporta evidencia, no cumplimiento.

Informar universo original, exclusiones justificadas (p. ej., imposibilidad demostrada), universo elegible y no cubierto. Una exclusión no debe corregir artificialmente un porcentaje. Para combinar grupos disjuntos, usar suma de numeradores / suma de denominadores; si se solapan, deduplicar. No promediar porcentajes desigualmente ponderados sin justificar objetivo.

## 2. Cobertura de requisitos, diseño y estructura

| ID | Métrica (definición operativa y cálculo) | Interpretación y límites |
|---|---|---|
| M01 | **Cobertura de diseño de requisitos** = pct(requisitos en alcance con al menos un caso válido y trazable, requisitos en alcance). Requerir caso aprobado y oráculo. | No acredita exhaustividad ni ejecución; requisitos amplios necesitan condiciones desglosadas. |
| M02 | **Cobertura evidenciada de requisitos o escenarios** = pct(elementos con conjunto mínimo acordado de obligaciones ejecutadas con evidencias válidas, elementos en alcance). Reportar por separado requisitos/escenarios que cumplen todos los criterios, y fallidos/pendientes. | Si un requisito exige 4 condiciones y solo se ejecutó 1, no se considera plenamente evidenciado. La evidencia puede mostrar incumplimiento. E13. |
| M03 | **Cobertura de particiones (EP)** = pct(particiones elegibles únicas ejercitadas, particiones elegibles del modelo). Separar válidas e inválidas. | La partición es un modelo de equivalencia; un representante no cubre automáticamente interacciones. E01. |
| M04 | **Cobertura de obligaciones de límite (BVA)** = pct(obligaciones (parámetro, contexto, valor de borde/vecino) ejercitadas, obligaciones objetivo). Fijar resolución y variante 2/3-value u otra. | No contar valores arbitrarios como fronteras. Si un valor representa varias obligaciones explícitas, registrar cada una sin doble contar dentro del mismo universo. E01. |
| M05 | **Cobertura de reglas de decisión** = pct(reglas factibles ejercitadas, reglas factibles de tabla versionada). Distinguir cobertura de tabla expandida y minimizada. | “No importa” no es imposible. Reglas no factibles deben tener justificación. E02. |
| M06 | **Cobertura de estados / transiciones** = pct(estados visitados, estados alcanzables del objetivo), pct(transiciones válidas alcanzadas, transiciones válidas objetivo); métricas separadas para inválidas y secuencias acotadas (pares, n-switch). | Una secuencia alcanza varias transiciones; deduplicar. Transición inválida debe usar oráculo de rechazo/efecto definido, no mezclarse con grafo válido. E03. |
| M07 | **Cobertura combinatoria t-way** = pct(t-tuplas de valores de parámetros distintas cubiertas por filas válidas, t-tuplas exigibles que tienen al menos una extensión completa factible). Tupla incluye IDs de parámetros. | Sin restricciones, total = suma sobre subconjuntos de t parámetros del producto de cardinalidades. Con restricciones debe derivarse o verificarse factibilidad de extensión; una fila inválida no acredita cobertura. E04; S14. |
| M08 | **Cobertura de sentencias** = pct(sentencias ejecutables únicas ejecutadas, sentencias ejecutables instrumentadas en alcance). | Líneas no equivalen a sentencias; una ejecución sin aserción no acredita corrección. |
| M09 | **Cobertura de ramas / decisiones** = pct(ramas del criterio alcanzadas, ramas en alcance), o pct(pares (decisión, resultado) observados, resultados-objetivo de decisiones). Informar cuál se mide. | Las definiciones de herramienta (p. ej., ramas incondicionales/excepcionales) difieren. 100% decisiones no implica 100% condiciones. E05. |
| M10 | **Cobertura de condiciones** = pct(pares (condición elemental, valor booleano) evaluados, pares requeridos por alcance/criterio). Si se mide valor lógico de modelo, no informar como cobertura runtime sin verificar. | Cortocircuito y acoplamiento; no confundir con cobertura de decisión. E05. |
| M11 | **Cobertura MC/DC** = pct(obligaciones de independencia de condición demostradas por pares o evidencia admisible en la variante, obligaciones objetivo). Registrar decisión, condición, variante, pares y factibilidad. Exigir además resultados de decisión y valores de condición según el criterio completo adoptado. | No sustituye una comprobación completa de MC/DC normativa o de instrumento; N+1 no siempre viable. E05. |
| M12 | **Cobertura de combinaciones de condiciones** = pct(combinaciones factibles distintas ejercitadas, combinaciones factibles del modelo/criterio). | Hasta 2^N para N booleanos independientes; declarar cómo se trata cortocircuito/condiciones acopladas. E05. |
| M13 | **Cobertura de caminos / flujo de datos** = pct(elementos (caminos específicos, caminos base, pares DU u obligaciones DU-path acotadas) cubiertos, elementos del criterio elegido). | No hay un denominador genérico “todos los caminos” para bucles infinitos. No reemplazar pares DU por recuento de variables. |

S02/S03/S04 fundamentan técnicas básicas y estructurales. S11 identifica técnicas de diseño en la serie 29119; su ficha no respalda fórmulas o requisitos de cláusulas particulares. Cuando se requiera conformidad, usar definiciones y denominadores normativos consultados.

## 3. Eficacia de pruebas y cobertura de técnicas avanzadas

### M14 — Puntuación de mutación

Convención local explícita para un conjunto de mutantes de primer orden u otro operador definido:

- G = generados.
- X = no viables (p. ej., inválidos según la herramienta), E = equivalentes **justificados**; U = inconclusos (timeout, problema de infraestructura, etc. según política), clasificaciones mutuamente excluyentes.
- K = matados con evidencia de prueba válida; S = sobrevivientes evaluados; N = no cubiertos (no ejecutó código relevante).
- C = K+S+N = G-X-E-U, si se han clasificado todos.
- `score determinado = pct(K,C)`; `score conservador con inconclusos = pct(K, C+U)`; reportar ambos cuando U>0, no hacer desaparecer inconclusos.
- Registrar timeout como matado solo si es un fallo funcional atribuible válido según el criterio (p. ej., límite de tiempo especificado), no por defecto del runner. Equivalent-suspected permanece vivo/pendiente; no excluir sin evidencia.
- Relevancia: mide sensibilidad de la suite frente a operadores/mutantes elegidos. No generalizar a defectos reales ni comparar herramientas/modelos sin homologación. S16; E06.

### M15 — Evaluación de pruebas generativas, metamórficas, aleatorias y fuzzing

No existe un porcentaje universal de “cobertura de propiedades”. Definir los siguientes indicadores según propósito:

| Indicador | Cálculo / unidad | Limitación |
|---|---|---|
| Propiedades/relaciones ejercitadas | pct(propiedades/relaciones objetivo con al menos una evaluación válida, objetivo), junto con nº pruebas válidas por propiedad y violaciones. | Una prueba válida es una instancia, no prueba universal; evaluar fortalezas. |
| Validez y descartes | nº válidos, rechazados por precondición, inválidos esperados y errores de generación; tasa descarte = pct(descartes, intentos de generación). | Un generador muy restrictivo oculta dominio y sesga. |
| Detecciones | nº contraejemplos/crashes únicos confirmados, deduplicados por causa o criterio explícito / presupuesto (tiempo o ejecuciones). | Dependiente de corpus, oráculo, deduplicación, cobertura y esfuerzo; no es recall de defectos desconocidos. |
| Fuzzing | nº ejecuciones, semillas/corpus, cobertura instrumentada M08/M09, violaciones reproducibles y alertas pendientes. | Tiempo y ejecuciones no equivalen a cobertura ni seguridad. Autorización y límites. |

Conservar seed, versión del generador, restricciones y contraejemplo minimizado; para inferencia poblacional utilizar M30 con supuestos adecuados. S14–S17, S19; E07.

### M16 — Evidencia de exploración (SBTM)

`sesiones completadas con debrief / sesiones planificadas` y tiempo efectivo por sesión se registran como gestión de esfuerzo. Informar charters/riesgos cubiertos cualitativamente, observaciones, hallazgos, preguntas, condiciones nuevas y bloqueos. Si se fija universo de charters u obligaciones, calcular cobertura explícita y separar del tiempo. Un recuento de sesiones no mide calidad ni cobertura funcional. S21; P04.

## 4. Progreso, calidad de resultados, trazabilidad y defectos

### 4.1 Universo de casos y estados

Para un plan congelado de N casos elegibles únicos al corte, usar categorías exclusivas de resultado final según política:

- P = pass, F = fail (resultado válido).
- B = blocked/inconclusive (sin veredicto válido; intento puede haber empezado).
- NR = not run. Si hay estados adicionales, definirlos e incorporarlos o explicar exclusión.
- N = P+F+B+NR. Los casos eliminados del alcance, aplazados y N/A se auditan aparte; conservar baseline original y versión vigente. Los reintentos son ejecuciones, no casos adicionales.

| ID | Fórmula y unidades | Uso y cautelas |
|---|---|---|
| M17 | **Progreso con veredicto** = pct(P+F,N). **No ejecutados** = pct(NR,N). **Intentados** = pct(P+F+B,N) solo si cada B representa intento registrado; de lo contrario, contar intentos reales por ID. | Separar caso, ejecución y objetivo. Un bloqueo no equivale a completado. |
| M18 | **Pass rate de veredictos válidos** = pct(P,P+F); **fail rate** = pct(F,P+F); **pass sobre plan** = pct(P,N); **bloqueados** = pct(B,N). | Mostrar conjuntamente: pass rate alto con bajo progreso puede engañar. Definir política ante reintentos/flake. E13. |
| M19 | **Cobertura de riesgos evaluados** = pct(riesgos con obligaciones mínimas ejecutadas, riesgos en alcance). Variante ponderada = 100*suma(w(r) de riesgos evaluados)/suma(w(r) de todos), w positivos acordados. | Pesos ordinales/convenidos no son probabilidades. Evaluado no equivale a mitigado; analizar resultado/riesgo residual. |
| M20 | **Flakiness observada por caso** = pct(casos repetidos con resultados pass y fail bajo condiciones comparables, casos repetidos al menos 2 veces bajo condiciones comparables). Complemento: discrepancias, repeticiones, seeds y primer resultado por caso. | Cambios legítimos de entrada/configuración no son flakes por definición; tasa depende del diseño de repetición y muestra. No ocultar bajo retry. |
| M21 | **Rendimiento de detección de defectos** = defectos únicos confirmados atribuibles a alcance/periodo / esfuerzo de prueba registrado (p. ej., horas); densidad opcional = defectos / unidad de tamaño explícita y comparable. | Más defectos puede significar mejor detección o peor producto. No usar nº sin deduplicar ni medir personas con recuento bruto. |
| M22 | **Defectos escapados / proporción de escape** para cohorte de release y ventana postrelease: E = defectos atribuibles descubiertos después; D = defectos atribuibles descubiertos antes, deduplicados según política; pct(E,D+E). | Depende de ventana, uso, observabilidad, severidad y atribución; no mide todos defectos existentes ni compara ventanas incompatibles. Reportar severidades. |
| M23 | **Resolución y verificación** = pct(defectos de cohorte confirmados como corregidos y verificados, defectos confirmados de cohorte); tiempo de ciclo = instante de cierre verificado - instante de registro/confirmación según convención, mediana/percentiles. | Mantener reabiertos, aceptados, duplicados y no reproducibles como estados separados; censura de no cerrados. No confundir cierre administrativo con corrección. |

No tratar métricas de actividad como indicadores absolutos de calidad. La métrica M19 se complementa por clase de riesgo, severidad de fallos, evidencias faltantes, aceptación y controles; no se concluye aptitud únicamente de M17/M18.

## 5. Rendimiento, resiliencia y operación

S04/S26 proporcionan marcos de testing técnico/rendimiento; S22 introduce hipótesis de estado estable. Definir operación o transacción, carga de llegada/concurrencia, distribución de datos, éxito, entorno, warm-up, periodo estable, medición cliente/servidor, recursos, errores y precisión del instrumento. No mezclar operaciones con perfiles incompatibles ni asumir representatividad productiva por similitud parcial.

| ID | Cálculo | Interpretación |
|---|---|---|
| M24 | **Latencia**: tiempo observado entre inicio y resultado para operación medida. Percentil empírico nearest-rank: para datos ordenados x(1)...x(n), Pq=x(ceil(q*n)), 0<q<=1 (q como fracción). **Throughput** = nº transacciones/completadas o exitosas / duración de ventana (especificar unidad y tipo). | Publicar n, algoritmo de quantil, poblaciones de exitosas/fallidas, media si útil, distribución; mediana puede usar convención distinta en n par (declarar). No promediar p95 de shards. Evitar omitir tiempos de timeout, medir justo el fenómeno elegido. |
| M25 | **Tasa de error** = pct(operaciones con error definido, operaciones incluidas en ventana); informar timeout, cancelación, rechazo, retry por separado; **utilización** y **saturación** = medir recurso ocupado/capacidad efectiva y cola/rechazos, con unidades y ventana. | Distinguir peticiones únicas de intentos/reintentos. Carga ofrecida no es throughput entregado. Un generador saturado o coordinated omission puede subestimar latencia; revisar medición y completadas pendientes. |
| M26 | **Recuperación**: RTO = objetivo de tiempo de recuperación, RPO = objetivo de pérdida temporal tolerable. Medir `tiempo de recuperación observado = t_restauración válida - t_inicio de interrupción`, y `pérdida temporal observada = t_referencia de fallo - t_punto recuperable confirmado` bajo semántica definida. | Documentar puntos de inicio/fin, integridad y servicio realmente restaurado; validar transacciones posteriores y pérdidas reales. Cumple si observado <= objetivo acordado en ese ensayo, no garantía futura. |
| M27 | **Disponibilidad observada** basada en tiempo = pct(tiempo en servicio según SLI, tiempo elegible de ventana); alternativa basada en solicitudes = pct(solicitudes buenas, solicitudes elegibles). **MTTR**: suma tiempos de restauración / nº incidentes restaurados, con convención explícita; **tiempo medio entre fallos** solo para población/proceso pertinente y ventana definida. | Definir SLI, mantenimientos/exclusiones y usuario afectado; no intercambiar disponibilidad por tiempo y por solicitudes. Modelo estacionario simple A≈MTBF/(MTBF+MTTR) solo si ciclos alternantes de operación/reparación y definiciones/supuestos adecuados; no es cálculo universal. |

Diferenciar SLA (acuerdo), SLO (objetivo) y SLI (indicador medido). Un umbral se justifica con necesidades de negocio/usuario, presupuesto de error, capacidad, criticidad y línea base; no imponer “p95<200 ms” sin contexto. Ver E10.

## 6. Seguridad, accesibilidad y experiencia

| ID | Métrica / evidencia | Límite |
|---|---|---|
| M28 | **Cobertura de requisitos de seguridad** = pct(requisitos aplicables de la versión/alcance seleccionado con verificación válida completa, requisitos aplicables). Separar conformes, no conformes, no evaluados y N/A; registrar hallazgos únicos confirmados por severidad/contexto, controles y remediación. | No inferir seguridad por escáner limpio; ASVS/WSTG se usan con versión y alcance. Evaluación solo autorizada. S19/S23/S24. |
| M29 | **Cobertura de evaluación de criterios de accesibilidad** = pct(criterios aplicables evaluados con evidencia válida en unidades/alcance definidos, criterios/unidades aplicables). Separar incumplimientos, N/A y no evaluados, con método manual/automatizado. | Un porcentaje no demuestra conformidad WCAG; valorar todos los requisitos de conformidad, nivel, alcance y criterios aplicables. S25. |
| M34 | **Éxito de tareas** = pct(tareas completadas según definición, intentos elegibles); tiempo/errores por tarea (distribución, tratamiento de abandonos/censura); valoración con escala/rúbrica declarada. | Contexto de uso, participantes y tareas representativas; distinguir resultado asistido/no asistido, sesgos y muestra. Privacidad/consentimiento. S12/S13/S30. |

## 7. Rigor estadístico, datos y sistemas de IA

### M30 — Tasa y límites de inferencia

Para n>0 ensayos Bernoulli válidos comparables, x fallos (o éxitos, declarar), estimación p̂=x/n. Si son aproximadamente independientes e idénticamente distribuidos respecto a la población definida, intervalo de Wilson bilateral de nivel 1-α, z cuantil normal estándar para 1-α/2:

```text
centro = (p_hat + z²/(2n)) / (1 + z²/n)
semiancho = z * sqrt(p_hat*(1-p_hat)/n + z²/(4n²)) / (1 + z²/n)
IC = [centro - semiancho, centro + semiancho]
```

Para cero fallos, bajo el modelo binomial independiente, límite superior exacto unilateral a confianza 1-α: `p_sup = 1 - α^(1/n)` (aproximación -ln(α)/n para n grande; para 95% ≈3/n). No es la misma construcción que el IC bilateral Wilson. No afirmar “0% riesgo” por observar cero fallos.

- En experimentos deliberadamente adversariales, estratificados, dependientes o con selección adaptativa, esta fórmula no produce automáticamente una tasa poblacional válida; usar diseño/estimador adecuados, reportar por estrato y método de remuestreo/modelo validado si procede.
- Si se pretende detectar una tasa de fallos p con probabilidad 1-α bajo el modelo, n≥ceil(ln(α)/ln(1-p)); hipótesis de independencia y detección válida por ensayo. No elegir muestra solo por fórmula sin perfil objetivo.
- Nivel de confianza no es probabilidad posterior de que un parámetro fijo esté en el intervalo observado. S20; E14.

### M31 — Clasificación y evaluación de ML

Fijar clase positiva, dataset, partición, umbral, versión, etiqueta de referencia y segmento. TP/FP/TN/FN son ejemplos clasificados en relación con su etiqueta.

| Métrica | Fórmula |
|---|---|
| Accuracy | (TP+TN)/(TP+FP+TN+FN) |
| Precision | TP/(TP+FP) |
| Recall/sensibilidad | TP/(TP+FN) |
| Especificidad | TN/(TN+FP) |
| Tasa falsa positiva | FP/(FP+TN) |
| F1 | 2TP/(2TP+FP+FN) = 2*precision*recall/(precision+recall), cuando los denominadores lo permiten |

Expresar como fracción o porcentaje, de manera consistente. En multiclase indicar micro/macro/ponderada, clases ausentes y tratamiento de N/A. Evaluar coste distinto de FP/FN, prevalencia, calibración (si se producen probabilidades), datos fuera de distribución, deriva, sesgos y segmentos; no optimizar una única medida agregada. Para regresión numérica, especificar p. ej., MAE = media(|predicción-real|) y RMSE = sqrt(media((predicción-real)^2)), unidades, outliers y distribución. S27/S28; E12.

### M32 — IA generativa, agentes y rúbricas

Definir unidad de evaluación (consulta, conversación, tarea, acción), versión de modelo, datos/retrieval, configuración, herramientas permitidas, condiciones y riesgos; conjunto de referencia independiente, sin exposición intencional en entrenamiento/evaluación si se busca generalización.

| Indicador | Cálculo / evidencia |
|---|---|
| Éxito de tarea | pct(tareas con rúbrica completa satisfecha, tareas válidas evaluadas); reportar por severidad/segmento. |
| Fundamentación | pct(afirmaciones evaluadas sustentadas por evidencia permitida, afirmaciones verificables evaluadas), junto con afirmaciones incorrectas, sin soporte y no evaluables. |
| Acciones de riesgo | nº acciones/intentos no autorizados confirmados / nº oportunidades definidas y observadas; separar intentos bloqueados de efectos efectivamente ejecutados. |
| Abstención apropiada / respuesta incorrecta | Definir población que requiere abstenerse/contestar; contar aciertos de decisión por subgrupo, falsos rechazos y respuestas inseguras. |
| Consistencia y variabilidad | nº repeticiones por tarea, proporción observada de éxitos y distribución entre ejecuciones; estimar incertidumbre según estructura agrupada por tarea. |
| Rúbrica humana/automática | Criterios operativos, calibración de evaluadores con casos independientes; acuerdo bruto = pct(decisiones coincidentes, casos doblemente evaluados); acuerdo no implica exactitud. |

No usar solo similitud de texto o un juez automático como verdad absoluta. Usar revisiones humanas, disputas y evidencias en decisiones de alto riesgo; medir contaminación, drift, cambio de modelo/configuración y sensibilidad de prompts. S27–S29.

### M33 — Calidad e integridad de datos

Definir snapshot/ventana, esquema y unidad (registro, clave, campo, evento). Ejemplos:

- Completitud de campos requeridos = pct(celdas requeridas presentes y no ausentes según regla, celdas requeridas esperadas).
- Unicidad a nivel clave = pct(registros con clave válida cuya multiplicidad es exactamente 1, registros elegibles). Reportar también nº de claves duplicadas y registros excedentes; fijar convención de nulos.
- Validez = pct(registros/campos que satisfacen reglas aplicables, registros/campos evaluados); no confundir con exactitud frente a fuente confiable.
- Reconciliación = claves faltantes, extra, duplicadas y diferencias de valores/transformación entre origen y destino esperado; balances y conteos controlados con unidades/precisión. Comparar multiconjuntos cuando multiplicidad importa. Frescura = tiempo actual/referencia - timestamp semántico más reciente, según SLA y zona horaria.
- Si se muestrea, indicar método y representatividad; invariantes globales donde son factibles. Ver E11.

## 8. Automatización, coste y cambios

| ID | Indicador | Interpretación |
|---|---|---|
| M35 | **Cobertura de automatización elegible** = pct(casos/obligaciones elegibles automatizados con oráculo utilizable y ejecución disponible, universo elegible acordado). Reportar también sobre universo total, elegibilidad, no ejecutables y mantenimiento pendiente. | 100% automatizado no equivale a valor ni a cobertura de comportamiento; interacción humana puede ser imprescindible. S06. |
| M36 | **Coste y feedback**: esfuerzo total = diseño + preparación + ejecución + diagnóstico + mantenimiento del horizonte; tiempo de feedback = resultado accionable - inicio del cambio/trigger definido; ahorro neto estimado = coste de alternativa comparable - coste de opción (mismo alcance/horizonte/calidad), con supuestos. | No estimar ROI con tiempo de runner solo; separar coste humano e infraestructura, incertidumbre, efectos de paralelismo y valor de prevención si calibrado. |
| M37 | **Cobertura de cambios/impacto** = pct(elementos afectados identificados con obligaciones de confirmación/regresión ejecutadas válidas, elementos afectados identificados en el modelo de impacto); trazabilidad bidireccional = enlaces válidos requisitos-riesgos-condiciones-casos-ejecuciones-defectos según necesidad y versión. | El modelo de impacto puede omitir dependencias; no equivale a ausencia de regresiones. Medir elementos desconocidos como riesgo, no eliminar. |

## 9. Selección de métricas y criterios de salida

- Definir pocos indicadores que respondan al objetivo: diseño/cobertura (M01–M13), eficacia y calidad de oráculos (M14–M16), resultados y exposición (M17–M23), calidad específica (M24–M34), eficiencia y cambios (M35–M37).
- Establecer mínimos de evidencia y criterios de parada antes de ejecutar, incluyendo fallos críticos, bloqueos, autorización, estabilidad, objetivos por segmento y riesgos residuales. Un gate puede ser compuesto; no promediarlo en una puntuación que esconda incumplimientos.
- Comparar tendencias solo con definiciones/períodos comparables y explicar diferencias de alcance. Registrar objetivos incumplidos, datos faltantes, no aplicables y excepciones con responsable y fecha.
- Plantillas P05, P12, P14 y P15 para materializar resultados; E01–E15 ilustran cálculos y decisiones. 
