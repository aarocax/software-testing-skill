# Plantillas metodológicas y artefactos de testing

**Identificador:** DOC-04 · **Versión:** 1.0 · **Fecha:** 2026-12-27  
**Ámbito:** estrategia, análisis, diseño, trazabilidad, ejecución, informes y mejora.  
**Fundamento:** S02–S07 y fichas S09/S10/S11 de [DOC-00](00_indice_fuentes.md); especialidades S14–S29 cuando proceda. Plantillas originales y adaptables, sin declaración de conformidad formal con ISO/IEC/IEEE 29119-3.

## Índice rápido

- 1. Convenciones de uso
- P01 — Estrategia y plan de pruebas
- P02 — Base de pruebas, condiciones y criterios de aceptación
- P03 — Especificación de caso y suite
- P04 — Carta y registro de testing exploratorio
- P05 — Matriz de trazabilidad y cobertura
- P06 — Registro de riesgos de producto y proceso
- P07 — Registro de selección y comparación de técnicas
- P08 — Modelos de diseño: particiones, límites, decisiones, estados y estructura
- P09 — Modelo combinatorio y restricciones
- P10 — Propiedades, modelos, mutación, fuzzing y otros enfoques avanzados
- P11 — Diseño de experimento de calidad no funcional, resiliencia o IA
- P12 — Registro de ejecución, evidencias y medición
- P13 — Informe de defecto o hallazgo
- P14 — Informe de ejecución y decisión de liberación
- P15 — Auditoría de pruebas, evaluación de madurez y mejora
- 2. Integridad mínima de entregables

## 1. Convenciones de uso

Los siguientes formatos son módulos, no requisitos de formato para toda conversación. Elegir los campos con valor para el objetivo/criticidad; ampliar cuando se requiera conformidad documentada. Indicar N/A con motivo, pendiente con responsable, supuesto con implicación, y no medido con su causa. No completar con evidencias inventadas.

| Entidad | ID sugerido | Ejemplo de enlace |
|---|---|---|
| Requisito/criterio | R- / AC- | R-012, AC-012-01 |
| Riesgo | RK- | RK-004 |
| Condición/obligación | CO- / OB- | CO-012-01, OB-DT-03 |
| Caso/suite | TC- / SU- | TC-031, SU-REG-01 |
| Evidencia de ejecución | RUN- / EV- | RUN-042, EV-042-001 |
| Defecto/hallazgo | DF- / H- | DF-007 |
| Acción/mejora/decisión | ACT- / DEC- | DEC-005 |
| Fuente, técnica, métrica y plantilla | Sxx, T-..., Mxx y Pxx | S14, T-BB05, M07, P09 |

Trazabilidad recomendada: requisito/objetivo → riesgo → condición/obligación → caso → ejecución/evidencia → defecto/decisión. Una relación puede ser muchos a muchos. Versionar identificadores, datos, criterio de cobertura, configuración y vigencia. Mantener historial de modificaciones o registros inmutables de resultados.

## P01 — Estrategia y plan de pruebas

**Uso:** un plan estratégico puede abarcar varios releases; un plan operativo concreta alcance, fechas y evidencias. No confundir criterio de entrada/salida con veredicto de un caso.

```markdown
# [Nombre del plan]
- ID / versión / responsable / aprobadores:
- Objeto de prueba, build/commit/release, base de pruebas (versiones):
- Objetivo y contexto de negocio/uso:
- Alcance (componentes, interfaces, niveles, tipos) / fuera de alcance y justificación:
- Supuestos, restricciones, dependencias, requisitos y normas realmente aplicables:
- Riesgos prioritarios (referencias RK-..., impacto/exposición/confianza):
- Estrategia: técnicas, niveles, objetivos de cobertura, oráculos y selección Dxx:
- Pruebas estáticas/dinámicas; automatizadas/manuales; colaboración y revisiones:
- Entornos, aislamiento, versiones, datos (síntesis/anonimización), configuración:
- Instrumentación, observabilidad, gestión de defectos y trazabilidad:
- Calendario/capacidad/coste; responsabilidades y dependencias:
- Autorización, límites y criterios de aborto/restauración para pruebas sensibles:
- Criterios de entrada (build, datos, permisos, dependencias, oráculos):
- Criterios de salida (objetivos medibles, cobertura, riesgos, fallos/bloqueos, excepciones):
- Gestión de cambios, confirmación y regresión:
- Entregables, métricas Mxx, frecuencia, destinatarios y decisión esperada:
- Riesgos de ejecución, contingencia, escalado y aceptación de riesgo residual:
```

| Hito | Responsable | Dependencia | Criterio observable | Estado/fecha |
|---|---|---|---|---|
| [hito] | [rol] | [dato] | [criterio y evidencia] | [estado] |

## P02 — Base de pruebas, condiciones y criterios de aceptación

**Uso:** extraer comportamiento verificable y resolver ambigüedades con interesados antes de diseñar. Registrar oráculo y reglas de aceptación sin forzar GWT.

| R/AC (versión) | Enunciado observable | Fuente y ubicación | Condición CO / riesgo | Partición/regla/estado | Oráculo y tolerancias | Ambigüedad/supuesto | Resolución/estado |
|---|---|---|---|---|---|---|---|
| R-... | [regla] | [doc/versión] | CO-.../RK-... | [ID] | [salida y efecto aceptable] | [pregunta] | [acuerdo o pendiente] |

```text
AC-[ID]: [objetivo]
Dado [estado inicial verificable y datos]
Cuando [una acción/evento inequívoco]
Entonces [resultado observable y criterio]
Y [efecto persistido, ausencia de cambio no permitido u otra condición]
Salvedades y errores esperados: [...]
Fuente / versión / responsable de aceptación: [...]
```

Revisión: una condición debe tener alcance, oráculo viable y trazabilidad. Si la regla no especifica precedencia, tolerancia, zona horaria, concurrencia o tratamiento inválido relevante, documentar la incertidumbre antes de concretar casos.

## P03 — Especificación de caso y suite

| Campo | Valor a completar |
|---|---|
| ID y título | TC-... / breve objetivo |
| Requisito, riesgo, condición y obligación | R-..., RK-..., CO-..., OB-... |
| Técnica(s), nivel y tipo | T-..., [nivel], [tipo/objetivo] |
| Prioridad / origen / versión | [prioridad acordada / fuente / versión] |
| Precondiciones y estado inicial | [datos preexistentes, permisos, dependencias, limpieza] |
| Datos de prueba | [valores exactos/particiones; versión/semilla y método de preparación] |
| Pasos, estímulos y aserciones | [secuencia inequívoca y observable] |
| Resultado esperado y efectos | [salida, estado, efectos colaterales, tolerancia, plazo y fuente] |
| Oráculo | [independencia, criterio válido, límites] |
| Postcondiciones / limpieza | [restaurar y verificar] |
| Entorno e instrumentación | [plataforma lógica, versiones, configuración y observables] |
| Automatización | [candidata/manual/híbrida, viabilidad y motivo] |
| Dependencias/bloqueos | [casos/servicios/permisos] |

Tabla de diseño compacta para conjuntos homogéneos:

| TC | R/RK/OB | Técnica | Precondiciones | Datos/estímulo | Resultado esperado verificable | Prioridad |
|---|---|---|---|---|---|---|
| TC-... | [IDs] | [T-...] | [estado] | [valores y acción] | [valor, cambio y/o rechazo] | [clase] |

Separar **resultado esperado** de **resultado real** (P12). Para pruebas automatizadas utilizar Arrange-Act-Assert / Given-When-Then según convenga; evitar sobreacoplamiento a implementación y secretos reales. Una suite SU-... define propósito, alcance, criterio de inclusión/orden/dependencias, casos, configuración, paralelización/aislamiento y objetivo de cobertura.

## P04 — Carta y registro de testing exploratorio

```markdown
# Sesión EXP-[ID]
- Charter/misión: explorar [objeto] para descubrir [riesgo/fallos] usando [ideas/recursos].
- Alcance y restricciones/autorización:
- Versión, entorno, datos/estado, observabilidad:
- Timebox / inicio y fin / participante:
- Heurísticas y condiciones objetivo:
- Itinerario/experimentos y resultados:
- Observaciones y riesgos emergentes:
- Defectos confirmados/posibles (IDs y evidencia reproducible):
- Condiciones cubiertas/no cubiertas, impedimentos, preguntas:
- Debrief: aprendizajes, evaluación del charter, acciones y pruebas de regresión propuestas:
```

| Tiempo/orden | Idea/estímulo | Datos/estado | Observación | Evidencia | Pregunta/hallazgo |
|---|---|---|---|---|---|
| [dato] | [acción] | [dato] | [resultado] | EV-... | H-... |

M16 mide sesiones/charters y esfuerzo; no convierte notas cualitativas en porcentaje exhaustivo.

## P05 — Matriz de trazabilidad y cobertura

**Uso:** probar que cada objetivo tiene obligaciones, casos y evidencias, y que cada caso se justifica. Mantener modelo/criterio versionado. Un diseño no ejecutado no cubre ejecución.

| R / RK | CO/OB (criterio y versión) | Técnica | TC | Cubre diseño | RUN/EV | Resultado | Estado de cobertura | DF/acción |
|---|---|---|---|---|---|---|---|---|
| R-.../RK-... | OB-... | T-... | TC-... | Sí/No | RUN-... | Pass/Fail/B/NR | Diseñada/Ejercitada/Verificada/Pendiente | DF-... |

Resumen por métrica:

| Mxx / versión de universo | Objetivo | Total original | Excluidos justificados | Elegibles | Diseñados | Ejercitados | Verificados | No cubiertos | Evidencia |
|---|---|---:|---|---:|---:|---:|---:|---|---|
| [M05] | [umbral y motivo] | [n] | [IDs/razón] | [n] | [n] | [n] | [n] | [IDs] | [enlace] |

Los conjuntos no se suman sin deduplicar. No verificado puede ser fallido, no ejecutado, no medido o bloqueado: distinguir.

## P06 — Registro de riesgos de producto y proceso

| ID | Escenario (causa → evento → impacto) / activo | Evidencia y controles existentes | Impacto | Exposición/probabilidad (escala) | Confianza | Clase | Obligaciones / tratamiento | Responsable | Residual y estado |
|---|---|---|---|---|---|---|---|---|---|
| RK-... | [evento] | [base] | [1–5 justificado] | [1–5 o medida calibrada] | [razón] | [clase] | [OB-, medidas] | [rol] | [dato/DEC-] |

Incluir fecha, versión de matriz, hipótesis, incertidumbre, dependencia, fecha de reevaluación y estado de aceptación. Para decisión residual: objetivo evaluado, resultados, controles no probados, riesgo cualitativo o cuantitativo con modelo explícito, responsable facultado y seguimiento. No declarar aceptado por defecto.

## P07 — Registro de selección y comparación de técnicas

| R/RK/OB | Patrón Dxx | Alternativa T-... | Cobertura/valor incremental | Oráculo y testabilidad | Coste/esfuerzo/horizonte | Limitación y complemento | Decisión y motivo |
|---|---|---|---|---|---|---|---|
| [ID] | D... | T-... | [obligaciones] | [medio/viable] | [unidad] | [huecos] | [elegir/descartar/condicionar] |

```markdown
DEC-[ID] — [objetivo]
- Obligaciones imprescindibles / filtros/autorización:
- Datos faltantes y supuestos:
- Alternativas viables y no viables (motivo):
- Técnica principal y complementos; nivel y tipo:
- Criterio de cobertura / oráculo / método de medición:
- Restricciones, coste estimado, sensibilidad y riesgo residual:
- Decisión, responsable, fecha y disparador de revisión:
```

## P08 — Modelos de diseño: particiones, límites, decisiones, estados y estructura

**A. Particiones y límites**

| Variable/contexto | Dominio y resolución | Partición ID / tipo | Representante | Frontera/vecinos objetivo | Oráculo | Caso/obligación |
|---|---|---|---|---|---|---|
| [var] | [dominio; paso] | EP-... / válida-inválida | [v] | [criterio y set] | [respuesta] | [TC/OB] |

**B. Tabla de decisión** (una columna por regla o filas por regla, elegir convención)

| Regla | Condición C1 | Condición C2 | Condición Cn | Factible / razón | Acción o salida | Casos |
|---|---|---|---|---|---|---|
| DT-... | T/F/valor/- | [dato] | [dato] | [sí/no] | [acción] | TC-... |

“-” = irrelevante en la regla agregada, no “imposible”. Registrar reglas ampliadas/agrupadas, precedencia, acciones exclusivas o múltiples, criterio y variantes.

**C. Estados y secuencias**

| Estado origen | Evento | Guarda | Estado destino | Acción/efecto | Validez | Transición ID | Casos |
|---|---|---|---|---|---|---|---|
| [origen] | [evento] | [condición] | [destino] | [oráculo] | [válida/inválida] | ST-... | TC-... |

Estado inicial, restablecimiento, representación de temporización, estados terminales, reglas de invalidación y criterio (estados/transiciones/pares/n-switch acotados). Las transiciones inválidas requieren oráculo definido.

**D. Caja blanca/MC/DC/flujo de datos**

| Unidad/decisión/CFG versión | Obligación ID (rama/condición/DU...) | Condiciones o camino | Caso(s)/par MC/DC | Factibilidad y criterio | Observación instrumentada | Resultado |
|---|---|---|---|---|---|---|
| [ubicación] | OB-WB-... | [datos] | TC-... | [variante, exclusión y razón] | EV-... | [estado] |

## P09 — Modelo combinatorio y restricciones

```markdown
# Modelo COMB-[ID] / versión
- Objetivo / riesgos / nivel:
- Parámetros y valores (particiones, representantes):
- Restricciones y justificación (no extrapolar):
- Fuerza t y grupos con fuerza variable (si procede):
- Universo de t-tuplas exigibles (extensión factible) / método de enumeración o comprobación:
- Generación (algoritmo/herramienta/versión/semilla, sin dependencia obligatoria):
- Casos de alto riesgo añadidos fuera del criterio:
- Oráculo por fila y casos:
- Verificación de restricciones por fila, cobertura M07, huecos, límites:
```

| Fila/caso | P1 | P2 | Pn | Válida según restricciones | Oráculo | Tuplas cubiertas/estado |
|---|---|---|---|---|---|---|
| TC-... | [v] | [v] | [v] | [sí/no + motivo] | [esperado] | [IDs] |

No inferir cobertura por usar un generador; verificar la salida y el universo.

## P10 — Propiedades, modelos, mutación, fuzzing y otros enfoques avanzados

| Campo | Especificación |
|---|---|
| ID, objetivo y técnica | [ADV-... / T-...] |
| Objeto y versión | [artefacto] |
| Propiedad/invariante/relación/oráculo | [formalización/pseudocódigo, precondiciones y tolerancia] |
| Modelo/generador/operador | [modelos de estados, distribución, restricciones, mutantes, gramática, referencia] |
| Datos/corpus/semilla | [versiones y parámetros]; estrategia de reducción de contraejemplos |
| Presupuesto | [nº, tiempo, profundidad, recursos] |
| Cobertura elegida | [obligaciones, métrica Mxx, objetivos y denominador] |
| Comparación y diagnóstico | [normalización, versionado, adjudicación de discrepancias] |
| Autorización/guardarraíles | [si fuzzing/fallos/seguridad, entorno y parada] |
| Evidencias | [entradas reducidas, seeds, salidas, trazas, mutantes, fallos y control] |
| Limitaciones | [oráculo parcial, representatividad, equivalentes, no cubierto e inconclusos] |

Registro de hallazgo generativo: ID, semilla, configuración, caso original, mínimo reproducible, propiedad violada, esperado/observado, repetición, evidencia, DF-.
Inventario mutación: mutante, operador, ubicación, estado (matado/vivo/no cubierto/equivalente justificado/no viable/inconcluso), prueba que distingue, evidencia. Calcular M14, sin omitir estados.

## P11 — Diseño de experimento de calidad no funcional, resiliencia o IA

```markdown
# Evaluación Q-[ID] / versión
- Objetivo de calidad, riesgo, requisito y fuente/edición aplicable:
- Hipótesis o criterio evaluable (definición, métrica Mxx y umbral justificado):
- Objeto y población, representatividad, muestra y estratos si procede:
- Perfil/escenarios de carga, tareas, perturbaciones o amenazas:
- Oráculo, instrumento, configuración, unidades, tolerancias:
- Datos y baseline/control, periodo y repeticiones:
- Entorno, dependencias y telemetría (sin datos sensibles):
- Autorización, recursos máximos, radio de impacto, abortos, rollback/restauración:
- Procedimiento, validez de medición y criterios de exclusión:
- Resultados esperados; evidencia real en P12; incertidumbre y limitaciones:
- Criterio de decisión/seguimiento:
```

| Especialidad | Campos adicionales |
|---|---|
| Rendimiento | Perfil de llegada/concurrencia, datos, warm-up, periodo estable, instrucciones del generador, timeouts, errores, percentiles/algoritmo, saturación. |
| Seguridad | Alcance autorizado, activos y controles, fuente de requisitos (versión/nivel/ID), tipos de evidencia no sensibles, manejo de descubrimientos y límites de experimentación. |
| Accesibilidad | Versión/nivel y alcance, criterio de éxito ID, unidad/estado de interfaz, método automático/manual/usuario, resultado y evidencia por criterio. |
| Resiliencia | Hipótesis de estado estable, grupo/control, fallo inducido, RTO/RPO, invariant/efecto, condición de aborto, verificación de restauración. |
| Datos/migración | Snapshot/ventana, esquema, claves y multiplicidades, regla de transformación, integridad, precisión y evidencia de reconciliación. |
| IA/ML/LLM/agentes | Versión/configuración/dataset/segmentos, oráculo/rúbrica y calibración, semillas/repetición, acciones permitidas, evaluación humana y abstención, contaminación y sesgo. |

## P12 — Registro de ejecución, evidencias y medición

| RUN / TC / intento | Fecha/versión | Entorno/config/datos/semilla | Esperado vigente | Observado (evidencia EV) | Estado | DF/bloqueo | Duración/observaciones |
|---|---|---|---|---|---|---|---|
| RUN-... / TC-... / 1 | [dato] | [dato] | [oráculo] | [dato real o pendiente] | P/F/B/NR | DF-... | [unidad] |

Si no se ha ejecutado, usar NR y evidencia pendiente; distinguir propuesta, revisión lógica y ejecución observada. Preservar reintentos, causas de cambio y regla para el veredicto del caso. Evidencia: origen, fecha, huella o versión, artefacto original/redactado, permiso/ubicación, sensibilidad.

| Mxx | Objetivo/unidad | Universo/alcance y versión | Numerador | Denominador | Exclusiones / faltantes | Resultado y ventana | Incertidumbre/evidencia | Acción |
|---|---|---|---:|---:|---|---|---|---|
| [M..] | [dato] | [dato] | [n] | [n] | [IDs/razón] | [valor] | [dato] | [DEC-] |

Para latencias y métricas no proporcionales, sustituir numerador/denominador por serie/algoritmo/tamaño de muestra y unidades; adjuntar datos agregados y fuente cuando se permita.

## P13 — Informe de defecto o hallazgo

```markdown
# DF-[ID] — [síntoma observable]
- Estado / fecha / responsable / versión / entorno:
- Requisito, condición, riesgo y caso/runs asociados:
- Severidad (impacto) / prioridad (urgencia de tratamiento) y justificación:
- Precondiciones y datos mínimos sin información sensible:
- Pasos de reproducción:
- Esperado (referencia/oráculo y edición):
- Observado (evidencia, código de respuesta, cambios/efectos):
- Frecuencia (ensayos y resultados observados), alcance y workaround:
- Análisis: causa confirmada o hipótesis separada, componente y dependencias:
- Evidencias (EV-..., logs redacted, trazas):
- Tratamiento/decisión, corrección y versión:
- Prueba de confirmación y regresión, estado de verificación/reapertura:
```

Clasificar hallazgo como defecto confirmado, problema de prueba/oráculo, entorno, ambigüedad o pendiente de análisis. No atribuir causa sin evidencia. La severidad y prioridad no son sinónimos.

## P14 — Informe de ejecución y decisión de liberación

```markdown
# Reporte REP-[ID]
- Versión del objeto / alcance / ventana / plan de referencia:
- Objetivos, criterios de entrada/salida y responsables:
- Resumen: N, P, F, B, NR; exclusiones y cambios de alcance:
- Cobertura diseñada, ejercitada y verificada por criterio Mxx:
- Evidencias de calidad no funcional, resultados y condiciones:
- Hallazgos/defectos únicos por impacto y estado; bloqueos/limitaciones:
- Riesgos residuales (RK...), controles no evaluados, retest/regresión pendientes:
- Comparación con objetivos y baseline comparable; incertidumbre:
- Recomendación (apto/no apto/condicional/no concluyente) y justificación:
- Alternativas, excepciones, responsables, fechas y próximos pasos:
- Fuentes, evidencias y decisiones trazables:
```

| Gate | Objetivo justificado | Resultado/evidencia | Estado (cumple/no cumple/no evaluado/N/A justificado) | Riesgo/acción |
|---|---|---|---|---|
| [gate] | [dato] | [Mxx/EV] | [estado] | [RK/DEC] |

El informe distingue recomendación técnica de autorización decisoria. Un criterio no evaluado no se marca “cumple”; si hay excepción, registrar responsable facultado y alcance.

## P15 — Auditoría de pruebas, evaluación de madurez y mejora

```markdown
# AUD-[ID] — Revisión del testing
- Objetivo, alcance, artefactos/versiones, marco de referencia:
- Criterios/requisitos aplicables, fuente exacta y método:
- Muestra, método de recopilación, límites y supuestos:
- Evaluación de testabilidad, cobertura, técnica, oráculos y trazabilidad:
- Revisión de resultados, métricas, automatización, datos y reproducibilidad:
- Hallazgos con criterio, condición observada, evidencia y consecuencia:
- Riesgos no evaluados, discrepancias y fortalezas:
- Alternativas de mejora, prioridad y coste/beneficio estimado:
- Recomendaciones, responsable, fecha objetivo y criterio de verificación:
- Declaración de límites; evitar declarar conformidad sin evaluación completa:
```

| H-ID | Criterio/fuente y edición | Observación y evidencia | Impacto/RK | Recomendación ACT | Prioridad | Responsable/plazo | Verificación de cierre |
|---|---|---|---|---|---|---|---|
| H-... | [dato] | [dato] | RK-... | ACT-... | [clase] | [dato] | [criterio] |

Si se utiliza un modelo de madurez, especificar modelo, niveles, dimensiones, requisitos y reglas de evaluación de forma previa; no asignar niveles de modelos externos sin criterios consultados. Evitar puntuaciones aparentes basadas en cantidad de documentación o número de pruebas.

## 2. Integridad mínima de entregables

Antes de utilizar un artefacto para tomar decisiones: verificar trazabilidad y versión, criterio observable, datos reproducibles, cobertura y denominadores, coherencia entre resultados/estados, exclusiones y riesgos residuales, privacidad/autorización y acceso a evidencia. No confundir una plantilla rellenada con un trabajo ejecutado. Para aplicar técnicas específicas consultar DOC-01/DOC-02, y calcular según DOC-03. DOC-05 proporciona ejemplos sintéticos resueltos.
