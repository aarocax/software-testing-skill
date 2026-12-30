# Matriz de selección, combinación y priorización de técnicas de testing

**Identificador:** DOC-02 · **Versión:** 1.0 · **Fecha:** 2026-12-27  
**Ámbito:** toma de decisiones basada en objetivos, riesgos, coste, testabilidad y evidencia; métodos aplicables en cualquier tecnología.  
**Fundamento:** S02–S07 (ISTQB/SWEBOK), S09 y S11 (alcance de procesos y técnicas en ISO), S14 (combinatoria), S19 (verificación), S12/S13 (modelos de calidad), S26–S29 (especialidades); identificación en [DOC-00](00_indice_fuentes.md). Las escalas, reglas de decisión y matrices siguientes constituyen una propuesta operativa propia, adaptable y no normativa.

## Índice rápido

- 1. Unidad de decisión y evidencia mínima
- 2. Riesgo: modelo explícito y adaptable
- 3. Matriz de selección por patrón del problema
- 4. Matriz por característica de calidad
- 5. Evaluación de alternativas y cartera combinada
- 6. Diseño de combinación y distribución por niveles
- 7. Selección de regresión y evolución
- 8. Proceso de decisión y salida trazable

## 1. Unidad de decisión y evidencia mínima

La unidad de decisión es una **obligación de prueba vinculada a un objetivo y riesgo**, no la técnica de moda. Para seleccionar una cartera de pruebas, describir primero:

| Factor | Preguntas / evidencia |
|---|---|
| Objeto y alcance | ¿Qué versión, componentes, límites, entorno y niveles? ¿Qué está explícitamente fuera? |
| Objetivo de calidad | ¿Qué comportamiento, criterio de aceptación, característica o requisito aplicable se desea evaluar? ¿Qué resultado observable decide? |
| Riesgo y criticidad | ¿Qué evento no deseado, consecuencia, exposición y controles? ¿Existen obligaciones imprescindibles? |
| Estructura del problema | ¿Dominios ordenados, condiciones, flujos, estados, decisiones, interacciones, contratos, aleatoriedad, temporización? |
| Base de pruebas | ¿Requisitos revisados, código, modelos, referencias, contratos, amenazas, incidentes, datos y/o perfil operacional? |
| Oráculo | ¿Resultado exacto, tolerancia, referencia independiente, relación, propiedad, rúbrica o umbral estadístico? ¿Qué no puede observar? |
| Testabilidad | ¿Control de entradas/estados/reloj/fallos, aislamiento y observabilidad? ¿Se dispone de instrumentación y permisos? |
| Viabilidad | Esfuerzo de diseño, preparación, ejecución, análisis y mantenimiento; recursos y ventanas; coste de retraso. |
| Restricciones | Seguridad, privacidad, autorización, presupuesto, compatibilidad, entorno, representatividad y dependencias. |

Si falta un dato que impide una decisión responsable, solicitarlo o proponer opciones condicionales con hipótesis. Una ausencia de requisitos es un hallazgo, no licencia para convertir suposiciones en requisitos. Revisar la base de pruebas (T-ST01) y usar exploración (T-EX01) para descubrir incertidumbre.

## 2. Riesgo: modelo explícito y adaptable

### 2.1 Evaluación ordinal inicial

Identificar cada riesgo con ID, escenario, consecuencia, activador, controles, fuente de estimación, responsable y estado. Hay riesgos de producto (fallos y calidad) y riesgos del proceso/proyecto (capacidad, entorno, recursos, dependencia, cronograma). La selección de pruebas se centra en reducir incertidumbre sobre riesgos de producto; las restricciones del proceso condicionan su viabilidad.

Propuesta de escala ordinal de 1 a 5, que debe anclarse al dominio antes de aplicarse:

| Nivel | Impacto potencial | Probabilidad/exposición estimada (cualitativa) |
|---|---|---|
| 1 | Consecuencia menor, local, reversible y de escaso alcance | Muy poco plausible dadas las evidencias disponibles |
| 2 | Degradación limitada, recuperación sencilla | Poco plausible |
| 3 | Afectación relevante, usuarios/operación con recuperación viable | Plausible |
| 4 | Pérdida importante, indisponibilidad o afectación extensa | Probable |
| 5 | Consecuencia crítica para personas, activos, obligaciones o continuidad | Muy probable/exposición recurrente |

Estas etiquetas no representan probabilidades numéricas, costes ni intervalos equiparados. Para una primera clasificación usar una matriz local acordada, por ejemplo:

| Impacto (filas) / exposición (columnas) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| 5 | Alto | Crítico | Crítico | Crítico | Crítico |
| 4 | Medio | Alto | Alto | Crítico | Crítico |
| 3 | Bajo | Medio | Alto | Alto | Crítico |
| 2 | Bajo | Bajo | Medio | Medio | Alto |
| 1 | Bajo | Bajo | Bajo | Medio | Medio |

Ajustar activadores de escalado: requisitos de cumplimiento aceptados, seguridad de personas/datos, pérdida irreversible, falta de rollback, incumplimientos críticos de contrato, riesgo desconocido de gran impacto. No rebajar una obligación por falta de datos ni sumar productos de ordinales como pérdida esperada. Si se usan probabilidades y consecuencias monetarias **calibradas**, definir horizonte/unidad, dependencias, distribución e incertidumbre; solo entonces puede calcularse una expectativa de pérdida en su modelo.

**Incertidumbre:** documentar confianza alta/media/baja con causa observable (historial, evidencia, juicio experto, falta de datos). Si impacto serio y probabilidad desconocida, tratar como pendiente de diagnóstico o aumentar exploración/cobertura en lugar de asignar cero.

### 2.2 Tratamiento de prioridades

| Clase (propuesta) | Decisión de diseño | Evidencia previa a liberar |
|---|---|---|
| Crítico | Oráculo explícito, diversidad de técnicas, negativo/límite, modos de fallo y controles; revisión independiente según riesgo. | Gates acordados; riesgo no evaluado, fallos o bloqueos críticos impiden declarar aptitud hasta decisión autorizada y tratamiento. |
| Alto | Cobertura definida de requisitos y condiciones/riesgos; selectividad de combinaciones y regresión por impacto. | Cobertura objetivo y fallos relevantes revisados, excepciones con responsable y justificación. |
| Medio | Técnica focalizada, representantes y regresión proporcional. | Resultados/limitaciones suficientes, priorizar huecos de mayor impacto. |
| Bajo | Pruebas representativas y exploración cuando aporte valor, sin eliminar obligaciones. | Riesgo residual identificado y decisión de cobertura explícita. |

No hay porcentaje universal de cobertura o pasadas obligatorio. Un riesgo «tratado por pruebas» significa que se recogió evidencia asociada; no que desapareció. El riesgo residual se reevalúa con controles, resultados, incertidumbre y alcance, y se acepta por la autoridad correspondiente.

## 3. Matriz de selección por patrón del problema

Usar IDs Txx de [DOC-01](01_catalogo_tecnicas_testing.md). La técnica principal es un punto de partida; combinar complementos según riesgo y restricciones. Los IDs Dxx identifican reglas de decisión propias.

| Regla | Señal que justifica aplicar | Técnica(s) preferente(s) | Complemento de alto valor | Evidencia / riesgo que queda |
|---|---|---|---|---|
| D01 | Dominio de entrada/salida con clases ordenadas y restricciones | T-BB01, T-BB02 | T-AD02, T-EX02, T-WB02 | Particiones/bordes cubiertos, aserciones; interacciones y comportamiento interno restantes. |
| D02 | Reglas dependientes de varias condiciones de negocio | T-BB03 | T-BB05, T-ST01, T-EX04 | Reglas factibles y prioridades, imposibles justificadas; no garantiza valores límite intra-regla. |
| D03 | Etapas, estados, guardas o efectos en secuencia | T-BB04, T-AD03 | T-AD10, T-AD02, T-AD08 | Grafo, secuencias, inválidas, invariantes; pares/secuencias largas no cubiertas. |
| D04 | Muchos parámetros, plataformas o configuraciones | T-BB05 | T-BB01, T-BB02, T-BB03 | Modelo y cobertura de t-tuplas válidas; interacciones de orden superior pendientes. |
| D05 | Flujo completo con usuario o sistema externo | T-BB06, T-EX04, T-AD11 | T-BB03, T-EX01, T-AD08 | Oráculo de negocio, efectos globales y contratos; casos internos no garantizados. |
| D06 | Código con decisiones complejas y riesgo lógico | T-WB01–T-WB05 según alcance | T-BB01/02/03, T-AD01 | Obligaciones estructurales, versión y criterio; cubrir código no valida negocio. |
| D07 | Camino y flujo de datos, bucles, recursos o complejidad | T-WB06, T-WB07, T-ST02 | T-AD02, T-AD05, T-AD10 | Caminos/DU factibles elegidos; límites de la exploración, caminos no enumerables. |
| D08 | Oráculo exacto caro o no disponible | T-AD02, T-AD04, T-AD06 | T-AD03, oráculo experto, subconjunto con resultado exacto | Relación o diferencia observable con límites; cumplimiento de propiedad no implica corrección global. |
| D09 | Pruebas existentes con cobertura alta pero dudas de eficacia | T-AD01 | Revisión de aserciones, T-BB01/02/03, T-AD02 | Mutantes matados/vivos/no cubiertos, equivalentes; coste y representatividad. |
| D10 | Dominio muy amplio, entradas no previstas, parser/interfaz crítica | T-AD05, T-AD07 | T-BB01/02, T-AD02, T-ST02 | Semillas, corpus, oráculo de fallos, límites y deduplicación; no demuestra seguridad/ausencia de defectos. |
| D11 | Incertidumbre, información débil o riesgos humanos/UX | T-ST01, T-EX01, T-EX02/03 | T-EX04, T-BB06 y conversiones a regresión | Charter, hallazgos, condiciones y riesgos; evidencia no exhaustiva. |
| D12 | Sistemas concurrentes, integraciones y dependencia de orden/tiempo | T-AD10, T-AD11, T-BB04 | T-AD08, T-AD03, T-AD02 | Intercalados, garantías de idempotencia/progreso, semántica y telemetría; planificador no exhaustivo. |
| D13 | Tolerancia a fallos, resiliencia o recuperación | T-AD08, T-AD09 | T-AD10, T-BB04, T-AD12 | Hipótesis, SLI, RTO/RPO e invariantes con guardarraíles y abortos; ruido y perturbaciones no representativas. |
| D14 | Migración, integridad, consistencia o transformación de datos | T-AD12, T-BB01/02/03 | T-AD02, T-AD04, T-AD10 | Claves, multiplicidad, reglas, balances y ventana; coincidencia de totales insuficiente. |
| D15 | Modelo de IA, salida probabilística, agente o decisión evaluada por humanos | T-AD07, T-AD04, T-AD02, T-AD11 | T-EX01, T-BB05, T-AD05 (autorizado), revisión humana | Dataset y estratos, repeticiones, rúbrica, versionado, incertidumbre; no extrapolar a distribución futura o tareas nuevas. |

**Regla de independencia:** una prueba que cumpla varias obligaciones aporta valor múltiple, pero no contar varias veces la misma obligación ni inferir otras no verificadas porque el caso “pasó”. Una técnica no aplicable (por ejemplo, BVA sobre categorías sin orden) no se fuerza; registrar motivo.

## 4. Matriz por característica de calidad

S12/S13 fundamentan la necesidad de distinguir calidad de producto y calidad en uso. La tabla es un mapa de objetivos operativo propio, no reproducción del listado de subcaracterísticas normativas. 

| Objetivo | Base de pruebas | Oráculo y variables | Selección típica |
|---|---|---|---|
| Adecuación funcional | Requisitos, reglas, contratos, criterios de negocio | Resultado, transición y efectos verificables | D01–D05, D08; escenarios de aceptación. |
| Rendimiento | Perfil de carga, objetivos de latencia/throughput/error, capacidad | Distribución por operación, percentiles, tasa, recursos y ventana | Carga/base, estrés/pico/resistencia/volumen según objetivo; partición por perfil, modelo de cola si procede. S26. |
| Seguridad y privacidad | Modelo de amenazas, controles adoptados, versión y requisitos de seguridad aplicables | Control efectivo, riesgo e impacto, ausencia de efectos no autorizados observables | D06–D10, D12, S19/S23/S24; análisis/manual/automatizado con alcance autorizado. |
| Accesibilidad | WCAG aplicable cuando es web; criterios y alcance acordados | Criterio de éxito y evidencia por evaluación automática, manual y humana | D05, D11; teclado, foco, semántica, alternativas, contraste y ayuda según criterio. S25. |
| Usabilidad/contexto de uso | Tareas, usuarios representativos y criterios acordados | Éxito de tarea, tiempo, errores y satisfacción con método explícito | D05, D11, evaluación de usuarios, ciclos cualitativos/estadísticos. |
| Compatibilidad e interoperabilidad | Configuraciones y contratos versionados | Semántica, compatibilidad hacia delante/atrás según declaración | D04, D05, D12. |
| Fiabilidad/disponibilidad | Perfil realista, SLO, modos de fallo | Fallo por demanda/tiempo, disponibilidad, invariantes | D10, D12, D13; monitorización y diagnóstico. |
| Mantenibilidad/testabilidad | Código, arquitectura, políticas de cambio | Complejidad, defectos, facilidad de aislar/observar; análisis cualitativo | D06, D07, D09, T-ST01/02; ninguna métrica aislada basta. |
| Recuperación/migración/datos | Estrategia e invariantes, puntos de restauración, ventanas | Integridad, latencias, RTO/RPO, consistencia y rollback | D13/D14, T-BB04, T-AD11. |
| Calidad de IA y agentes | Tareas, datasets, consecuencias de acciones, criterios de confianza | Métricas por segmentos, rúbricas calibradas, invariantes, control de acciones y abstención | D15, pruebas adversariales autorizadas, simulación de herramientas, revisión humana. S27–S29. |

## 5. Evaluación de alternativas y cartera combinada

### 5.1 Filtros antes de puntuar

Descartar o condicionar candidatos que no puedan demostrar el objetivo, carezcan de un oráculo razonable, incumplan autorización, dependan de recursos inaccesibles, no representen el riesgo o dupliquen obligaciones sin aportar evidencia adicional. Aplicar primero obligaciones imprescindibles y gates acordados.

Para cada candidato viable registrar:

| Criterio | Escala operativa propuesta |
|---|---|
| Adecuación al riesgo/objetivo | Alta: prueba directamente el modo de fallo; media: cubre parte; baja: evidencia indirecta. |
| Cobertura incremental | Obligaciones nuevas y factibles que cubriría, no porcentaje estimado sin enumerarlas. |
| Fiabilidad del oráculo | Alta/media/baja con justificación (independencia, determinismo, juicio humano, tolerancia, error). |
| Testabilidad y reproducibilidad | Control, observación, diagnóstico y repetición posibles. |
| Esfuerzo y coste total | Diseño + datos/entorno + ejecución + análisis + mantenimiento, con unidad y horizonte. |
| Tiempo de respuesta | Feedback por ciclo, paralelización, dependencia de entorno. |
| Diversidad de evidencia | Modo de fallo nuevo, oráculo independiente, nivel complementario; evitar solo redundancia. |
| Viabilidad de automatización | Frecuencia, estabilidad del contrato, oráculo, coste y mantenimiento; no equivale a conveniencia automática. |

Una decisión multicriterio puede usar escalas ancladas y pesos acordados **solo** como instrumento de preferencia: declarar pesos, normalización, incertidumbre y sensibilidad. No denominar su salida “probabilidad de fallo”, “eficacia” o “coste esperado” si las escalas son cualitativas.

### 5.2 Heurística para distribuir un presupuesto

Si se dispone de un conjunto finito de obligaciones, coste comparable y peso de prioridad **convencional** (no probabilidad), puede emplearse una variante heurística de cobertura de conjuntos:

- U = universo de obligaciones factibles; H = subconjunto imprescindible; C = obligaciones cubiertas de forma demostrable por pruebas seleccionadas.
- Cada candidato t tiene un conjunto O(t) de obligaciones que verifica con oráculo y un coste c(t)>0 para el horizonte definido; w(o) es un peso acordado.
- Primero seleccionar pruebas suficientes para H, teniendo en cuenta dependencias y gates; si no cabe en presupuesto, escalar y hacer visible el déficit.
- Después elegir sucesivamente un candidato factible con mayor valor incremental por coste:

  `beneficio relativo(t) = suma(w(o) para o en O(t) \ C) / c(t)`

- Actualizar C, reevaluar dependencia, incertidumbre, oráculos y diversidad. Parar cuando se cumplan objetivos, presupuesto o no haya valor incremental positivo.
- Registrar obligaciones sin cubrir e impacto residual. La heurística es voraz, no garantiza el óptimo global; si hay costes compartidos, dependencias o sinergias, considerar optimización de conjuntos con restricciones y validar factibilidad.

Ejemplo original para decidir esfuerzo, no para medir eficacia: U={O1,O2,O3,O4}, pesos convenidos {5,3,2,1}, O1 imprescindible. Candidatos A={O1,O4}, coste 3; B={O1,O2}, coste 4; C={O2,O3}, coste 2; D={O3,O4}, coste 2. Presupuesto 5. Si se elige A primero por ser la opción imprescindible de menor coste, C cubre el resto con coste total 5. Si se elige B, no caben C o D. En este pequeño modelo A+C cubre 4/4; no prueba que “A” sea mejor en otro contexto; primero revisar sus oráculos/alcance y si las estimaciones se cumplen.

## 6. Diseño de combinación y distribución por niveles

| Necesidad | Estrategia inicial | Condición de ampliación |
|---|---|---|
| Mucha lógica determinista | EP/BVA/DT/PBT cercanas a la regla; cobertura estructural donde interese | Contrato e integración para efectos reales; E2E para negocio. |
| Reglas y estado dependiente | DT local + ST/MBT de secuencias + propiedades de invariantes | Concurrencia, temporización y recuperación de estado. |
| Configuraciones numerosas | Modelo combinatorio restringido; t=2 si riesgo lo admite | t superior por grupos de interacción crítica y combinaciones históricas problemáticas; siempre límites y casos de alto riesgo explícitos. |
| Dependencias heterogéneas | Contrato consumidor/proveedor y pruebas de integración representativas | E2E selectivo y perturbaciones de dependencias con autorización. |
| Sistemas de alto riesgo | Diversidad de oráculo, revisión independiente, pruebas negativas, estructurales y de comportamiento | Evidencia normativa específica consultada, validación independiente y decisión de aceptación. |
| Legacy/deuda | Caracterización, inspección, pruebas de contrato y regresión focalizada | Elevar mutación, mejoras de testabilidad y sustitución gradual de golden masters frágiles. |
| Fluctuación/no determinismo | Control de semillas, reloj, datos, configuración y repetición | Perfil estadístico explícito, presupuesto de confianza y medición de ruido; no ocultar flakes. |

Distribuir pruebas en ciclos: pre-merge (rápidas y deterministas + análisis estático pertinentes); integración (contratos, componentes acoplados); preliberación (escenarios críticos, no funcionales); validación operativa autorizada (telemetría, comprobaciones acotadas, rollback); periódico (profundidad, mutación, fuzz, carga, restauración). Los niveles y cadencias son configurables; cada gate tiene criterio, responsable y mecanismo de excepción.

## 7. Selección de regresión y evolución

1. Identificar versiones, cambios en código, requisitos, esquema/datos, dependencias, configuración, infraestructura, modelo y entorno.
2. Relacionar cambio con riesgos, condiciones, contratos, consumidores, flujos, controles y defectos históricos; distinguir confirmación específica de regresión.
3. Probar primero cambios críticos e interfaces afectadas, pruebas del defecto original y vecinos, caminos dependientes; ampliar cuando no se conozca el impacto.
4. Mantener red de seguridad transversal (smoke y flujos críticos), comprobar pruebas afectadas y obsoletas, registrar qué suite/versión se omite y por qué.
5. Revisar tendencias con M17–M23 y riesgo residual. Un cambio en oráculo o expectativas legítimas exige revisar requisitos, no ajustar aserciones únicamente para “hacer pasar” la prueba.

## 8. Proceso de decisión y salida trazable

| Paso | Salida | Plantilla |
|---|---|---|
| 1. Delimitación y base | Objetivos, criterios, versiones, hipótesis, testabilidad | P01/P02 |
| 2. Riesgos y obligaciones | Riesgos, exposición, impacto, prioridades y obligaciones imprescindibles | P06 |
| 3. Selección | Regla Dxx aplicable, técnica principal y complementos, alternativas descartadas, coste y autorización | P07 |
| 4. Diseño | Universo de cobertura, casos, oráculos, datos, restricciones y criterio | P03/P05/P08–P11 |
| 5. Ejecución/validación | Evidencia, entorno, resultado, incidencias, métricas calculadas con denominador y ventana | P12/P13 |
| 6. Decisión | Cobertura alcanzada, objetivos no logrados, riesgos residuales, excepciones, siguiente acción | P14/P15 |

### Registro mínimo de selección (ejemplo de formato)

| Objetivo/requisito | Riesgo/criticidad | Regla | Técnica y complemento | Obligación | Oráculo | Nivel | Coste relativo | Métrica/objetivo | Límites y decisión |
|---|---|---|---|---|---|---|---|---|---|
| R-001 | RK-001 / Alto | D02 | T-BB03 + T-BB02 | Reglas factibles y bordes de importe | Resultado y efecto observable según especificación revisada | Componente + integración | Medio | M05: todas reglas factibles de tabla v1; M04: obligaciones de borde definidas | Interacciones fuera de tabla y concurrencia requieren D12 si hay actualización compartida. |

Este registro no declara cobertura ejecutada. Tras ejecución, incorporar conjunto cubierto, faltante y evidencias. Ejemplos resueltos en DOC-05; plantillas completas en DOC-04.
