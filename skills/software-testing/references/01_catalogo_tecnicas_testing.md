# Catálogo avanzado de técnicas, enfoques y ámbitos de testing

**Identificador:** DOC-01 · **Versión:** 1.0 · **Fecha:** 2026-12-27  
**Alcance:** diseño, análisis y evaluación de pruebas de software, independiente de lenguaje, plataforma, arquitectura y proveedor.  
**Fuentes:** IDs Sxx definidos en [DOC-00](00_indice_fuentes.md). El catálogo es una clasificación operativa propia fundamentada en las referencias, no una reproducción de ISO/IEC/IEEE 29119-4 ni una lista cerrada.

## Índice rápido

- 1. Modelo de clasificación
- 2. Caja negra: técnicas basadas en especificación
- 3. Caja blanca: técnicas basadas en estructura
- 4. Técnicas basadas en experiencia y colaboración
- 5. Evaluación estática
- 6. Técnicas y enfoques avanzados
- 7. Niveles, objetivos y oráculos por contexto
- 8. Estrategia, diseño para automatización y operación continua
- 9. Extensión y gobierno del catálogo

## 1. Modelo de clasificación

Una prueba puede pertenecer simultáneamente a varias dimensiones. Ejemplo: prueba de integración, regresión funcional automatizada, derivada de una tabla de decisión, ejecutada en CI y priorizada por riesgo. No son alternativas mutuamente excluyentes.

| Dimensión | Pregunta que responde | Ejemplos |
|---|---|---|
| Actividad | ¿Se ejecuta el objeto de prueba? | Estática (revisión, análisis); dinámica (ejecución). |
| Nivel | ¿Qué unidad/sistema se evalúa? | Componente, integración de componentes, sistema, integración de sistemas, aceptación. |
| Tipo/objetivo | ¿Qué propiedad o finalidad interesa? | Funcional, seguridad, rendimiento, confirmación, regresión. |
| Técnica de diseño | ¿Cómo se derivan condiciones y casos? | Equivalencia, límites, tablas, estados, ramas, mutación, propiedades, combinatoria. |
| Enfoque/estrategia | ¿Cómo se decide, organiza o explora el testing? | Riesgos, exploración, basado en modelos, caos, continuo; caja gris. |
| Práctica de desarrollo | ¿Cómo se integra realimentación? | TDD, BDD, ATDD, shift left/right. |
| Forma de ejecución | ¿Cómo se materializa la prueba? | Manual, automatizada, híbrida; local, integración, producción autorizada. |
| Herramienta | ¿Con qué se instrumenta? | Analizador estático, generador, ejecutor, simulador, observabilidad. |

*QA* se orienta a proporcionar confianza en procesos y calidad; *QC* a evaluar productos/resultados. Testing aporta evidencia a ambos, pero no equivale a todo QA. Verificación contrasta productos con requisitos especificados; validación con necesidades/uso previsto. Testing reduce incertidumbre e identifica discrepancias, no demuestra ausencia universal de defectos. (S01, S02, S07, S08.)

### 1.1 Artefactos y condiciones comunes

- **Base de pruebas:** requisitos, riesgos, contratos, modelos, código, criterios de calidad, incidentes, restricciones, normas aplicables. Identificar versión.
- **Condición de prueba:** aspecto verificable del comportamiento, estructura o riesgo. **Caso:** datos, precondiciones, estímulos y resultados observables. **Suite:** conjunto organizado de casos con propósito común.
- **Obligación de cobertura:** elemento que una técnica exige recorrer/comprobar respecto de un criterio explícito (partición, regla, transición, rama, t-tupla, propiedad...). Contar elementos únicos, no número de casos.
- **Oráculo:** mecanismo para decidir si el comportamiento observado es aceptable: especificación, cálculo independiente, modelo, invariante, referencia, comparación diferencial, relación metamórfica, propiedad estadística/rúbrica o valoración humana. Comprobar independencia y fiabilidad; un oráculo incompleto puede ocultar defectos.
- **Testabilidad:** facilidad de controlar entradas, dependencias, reloj, datos, estados y fallos, observar salidas/efectos y atribuirlos. Si no puede observarse una obligación, declarar no medida, no alcanzada o bloqueada según evidencia.
- Defecto, fallo observado y error humano no son sinónimos. Una prueba fallida puede deberse al producto, datos, oráculo, entorno o prueba; analizar causa antes de clasificar.
- Cobertura, criterios de éxito, trazabilidad y límites se documentan con DOC-03 y DOC-04, no se infieren del nombre de la técnica.

## 2. Caja negra: técnicas basadas en especificación

Se seleccionan entradas, salidas, situaciones o interacciones según el comportamiento especificado, sin necesitar el código. Los nombres T-BBxx permiten enlazar matrices y ejemplos.

| ID y técnica | derivación y obligación de cobertura | Fallos buscados y restricciones | Métrica / ejemplo |
|---|---|---|---|
| T-BB01 — Partición de equivalencia (EP) | Dividir dominios en clases de comportamiento esperado homogéneo; incluir clases válidas e inválidas y seleccionar representantes. Para cobertura de cada partición, cubrir cada clase al menos una vez; combinar si hay interacciones. | Validaciones, clases omitidas, tratamiento asimétrico; la equivalencia es hipótesis, no garantía. Separar causas inválidas cuando interese diagnosticar. | M03 / E01 |
| T-BB02 — Análisis de valores límite (BVA) | Identificar particiones ordenadas, puntos de cambio, granularidad y vecinos. Para 2 valores: comprobar los dos valores a ambos lados de cada frontera discreta; para 3 valores: respecto de cada valor de frontera pertinente, el valor y sus vecinos inmediato inferior/superior según el modelo y variante definidos (una frontera se puede representar por los dos valores adyacentes de clases). Declarar exactamente el conjunto objetivo para evitar ambigüedad. | Off-by-one, unidades, redondeo, inclusividad, rangos, desbordamiento. En continuos usar resolución y tolerancia justificadas; no aplicar a categorías sin orden. | M04 / E01 |
| T-BB03 — Tabla de decisión (DT) | Modelar condiciones, acciones y reglas; identificar combinaciones factibles, valores irrelevantes y restricciones. Cubrir cada regla factible del modelo elegido al menos una vez; refinar reglas agregadas si ocultan comportamiento. | Reglas de negocio contradictorias, prioridades, condiciones omitidas; una tabla minimizada no prueba todas las combinaciones completas. | M05 / E02 |
| T-BB04 — Transición de estados (ST) | Modelar estados, eventos, guardas, acciones, transiciones válidas y comportamiento frente a inválidas. Seleccionar secuencias para estados, transiciones válidas, pares de transiciones u otro criterio n-switch explícito. | Orden de operaciones, estado residual, transiciones inválidas, eventos repetidos, temporización. No confundir visitar estados con recorrer transiciones; vigilar combinatoria de secuencias. | M06 / E03 |
| T-BB05 — Combinatoria t-way (pairwise si t=2) | Definir parámetros, valores, restricciones y fuerza t. Generar filas válidas que cubran toda t-tupla extendible a una configuración factible. Aumentar t selectivamente para grupos de alto riesgo; comprobar cobertura calculada después de generar. | Defectos de interacción, configuraciones; pairwise no garantiza fallos de orden 3 o superior, ni comportamientos secuenciales ni oráculo. | M07 / E04 |
| T-BB06 — Escenarios, casos de uso y flujos | Modelar actores, objetivo, precondiciones, flujo principal, alternativos, excepciones, reglas y postcondiciones observables; cubrir flujos y puntos de bifurcación definidos. | Integración de comportamiento, experiencia, E2E; puede ser costoso y pasar por alto límites internos. Complementar con pruebas de menor nivel. | M02 / E02, E09 |

### 2.1 Derivación operativa

1. Descomponer el comportamiento en entradas, reglas, estados, secuencias y salidas.
2. Identificar dominios válidos y no válidos, dependencias y restricciones de factibilidad.
3. Elegir técnica por estructura del problema (DOC-02). Definir el criterio antes de generar.
4. Generar obligaciones y casos con un oráculo explícito. Reducir duplicados por obligación cubierta, no solo por igualdad superficial de entradas.
5. Revisar casos positivos, negativos, frontera, excepción y efecto colateral cuando corresponda; medir cobertura sobre el universo decidido.

La clasificación de EP, BVA, DT y ST se apoya en S02/S03; la combinatoria en S14. En BVA, distintas convenciones de enseñanza pueden enumerar valores de borde de ambas particiones. La variante práctica E01 usa el inicio y fin del intervalo válido como anclas y explicita su objetivo; si se exige CTFL 3-value estricto para ambas clases adyacentes, se amplía al conjunto mostrado en E01. Evitar informar que un conjunto es conforme a un criterio externo sin comprobarlo.

## 3. Caja blanca: técnicas basadas en estructura

Requieren código, modelo de control/datos o instrumentación suficiente. Fijar lenguaje, semántica real, alcance (incluye/excluye bibliotecas, generado, inalcanzable), y política de cobertura antes de medir. (S02, S04, S07, S11 [alcance].)

| ID y técnica | obligación y aplicación | límite / riesgo | Métrica / ejemplo |
|---|---|---|---|
| T-WB01 — Cobertura de sentencias | Ejecutar cada sentencia ejecutable del alcance instrumentado; mapear líneas vs sentencias (no equivalentes). | No obliga a recorrer cada resultado de decisión ni verificar efectos. | M08 |
| T-WB02 — Ramas / decisiones | Recorrer ramas del grafo de flujo de control definidas por el instrumento; para decisión, cubrir cada resultado posible de cada decisión. Registrar semántica de ramas, incluidas incondicionales si cuentan, excepciones y resultados múltiples. | No confundir cobertura de ramas con cobertura de cada condición elemental; decisión no idéntica a toda definición de branch. | M09 / E05 |
| T-WB03 — Cobertura de condiciones | Hacer que cada condición booleana elemental tome verdadero y falso cuando sea factible, observando la evaluación efectiva si así lo exige la métrica. | Puede cumplir sin cubrir ambas salidas de la decisión; cortocircuito y condiciones acopladas importan. | M10 / E05 |
| T-WB04 — MC/DC (Modified Condition/Decision Coverage) | Demostrar para cada condición su efecto independiente sobre el resultado de la decisión. En variante unique-cause: encontrar par de pruebas que difiera solo en la condición objetivo y cambie el resultado. Declarar variante, modelo, valores, factibilidad y si cortocircuito/masking es admisible. | No garantiza combinaciones múltiples ni otros defectos; dependencias lógicas pueden hacer pares imposibles. No asumir N+1 realizable siempre. | M11 / E05 |
| T-WB05 — Cobertura de combinaciones de condiciones | Cubrir todas las combinaciones factibles de valores de condiciones de una decisión. En N booleanos independientes, hasta 2^N; definir restricciones y evaluación. | Explosión combinatoria; usar MC/DC, t-way u objetivo ajustado si aceptado. | M12 / E05 |
| T-WB06 — Caminos y bucles | Seleccionar caminos en CFG, caminos independientes o familias acotadas (0/1/varias iteraciones, salidas, excepciones); establecer criterio concreto. | Bucles y recursión pueden producir infinitos caminos; caminos inviables, independencia de base no equivale a todos. | M13 |
| T-WB07 — Flujo de datos | Identificar definiciones, usos y pares DU alcanzables por caminos libres de redefinición. Elegir all-definitions, all-uses, all-DU-paths acotados, u otro criterio explícito. | Datos no inicializados, obsoletos, sobrescritura, usos anómalos; aliasing y concurrencia dificultan análisis. | M13 |

### 3.1 Cobertura estructural no es eficacia

Una sentencia o rama ejecutada sin aserciones sustantivas puede aportar poca confianza. Seleccionar pruebas por obligaciones estructurales y comportamiento; evaluar calidad de oráculos y mutación T-AD01. No comparar porcentajes entre instrumentos con universos distintos; no excluir código difícil para conseguir una cifra. Separar exclusiones justificadas, código inalcanzable demostrado y código no cubierto.

## 4. Técnicas basadas en experiencia y colaboración

(S02, S03, S21, S30.)

| ID y enfoque | cómo aplicarlo / resultado | limitación y guardarraíl |
|---|---|---|
| T-EX01 — Testing exploratorio / SBTM | Charter con misión, riesgo, alcance, heurísticas y timebox; aprendizaje, diseño y ejecución se retroalimentan. Registrar itinerarios, datos, observaciones, cobertura cualitativa y debrief. | No es «probar al azar» ni un sustituto general de regresión repetible. Si aparecen caminos críticos, convertir a pruebas reproducibles. M16/P04. |
| T-EX02 — Error guessing | Derivar casos de experiencia, taxonomía de defectos, incidentes, amenazas y modos de fallo (p. ej., vacío/nulo, duplicado, pérdida, desorden, expiración). | Sesgo hacia fallos conocidos; asegurar que cada conjetura tiene objetivo y oráculo. |
| T-EX03 — Basado en listas de comprobación | Checklist de condiciones observables, granularidad adecuada, versión, aplicabilidad y resultado por indicador. | Una marca no demuestra profundidad; actualizar frente a cambios, evidencia y nuevos riesgos. |
| T-EX04 — Ejemplos de aceptación colaborativos | Descubrir reglas con interesados, ejemplos positivos/negativos/límite, criterios verificables; transformar Given-When-Then en condiciones revisadas con negocio. | Es una práctica de especificación/colaboración; GWT es un formato, no garantiza cobertura. Complementar con EP/DT/ST. P02/P03. |

## 5. Evaluación estática

No exige ejecutar el objeto. Puede incluir resultados asistidos por herramientas; un hallazgo no es automáticamente un defecto confirmado. (S02, S04, S07, S19.)

| ID | enfoque | evidencia y limitación |
|---|---|---|
| T-ST01 — Revisión de artefactos | Examinar requisitos, modelos, casos, cambios, código, contratos, documentación; técnicas como lectura por perspectivas y checklist, inspección según criticidad. | Registro de hallazgos, ubicación, tipo, decisión y verificación de corrección. Reducir ambigüedades temprano; sesgos de revisión y falta de ejecución. |
| T-ST02 — Análisis estático automatizado | Verificar propiedades sin ejecución ordinaria: reglas, dependencias, tipos, flujo de datos/control, complejidad, debilidades de seguridad; fijar versión y configuración. | Alertas confirmadas, falsos positivos, reglas no cubiertas. Un informe limpio no demuestra seguridad o calidad completa. |
| T-ST03 — Métodos formales y comprobación de modelos | Formalizar propiedades e hipótesis; demostrar propiedades o buscar contraejemplos en el modelo, distinguiendo verificación formal de testing dinámico. | Evidencia válida dentro del modelo/supuestos; explosión de estados, abstracciones y correspondencia modelo-implementación. No afirmar prueba de todo el programa a partir de exploración acotada. |

## 6. Técnicas y enfoques avanzados

| ID y técnica/enfoque | diseño, criterio y oráculo | límites y complementariedad | Referencia / ejemplo |
|---|---|---|---|
| T-AD01 — Mutation testing | Aplicar operadores que crean variantes del objeto; ejecutar suite; mutante matado si una prueba distingue comportamiento con evidencia válida. Evaluar vivos, no cubiertos, equivalentes, no viables e inconclusos por separado. | Coste, operadores y representatividad; equivalentes difíciles de decidir; medir no prueba corrección. | S16 / M14 / E06 |
| T-AD02 — Property-based testing (PBT) | Expresar invariantes, pre/postcondiciones o relaciones generales; generar entradas válidas, inválidas cuando se especifique, y secuencias; conservar semilla, contraejemplo y reducción (shrinking). | Propiedades débiles o generadores sesgados; un conjunto finito no demuestra propiedad universal. | S17 / M15 / E07 |
| T-AD03 — Model-based testing (MBT) | Modelo de comportamiento independiente y observable (estado, contrato, flujo, reglas). Seleccionar criterios de cobertura de modelo y generar/adaptar casos con oráculo. | Modelo incompleto o mismo defecto que implementación; validar trazabilidad y exactitud, límites de generación. | S18 (histórica), S03 / E03 |
| T-AD04 — Metamorphic testing | Derivar caso origen y seguimiento por transformación; comprobar relación necesaria entre resultados bajo precondiciones. Ej.: invariancia a permutar entradas de una función simétrica. | Detecta violación de relación, no toda salida errónea; relación inválida o demasiado débil causa errores de evaluación. | S15 / M15 / E07 |
| T-AD05 — Fuzz testing | Generar o mutar entradas de forma masiva (sin estructura, con gramática o guiado por feedback); definir oráculos de crash, bloqueo, recursos, invariantes o contrato; deduplicar y minimizar. | Cobertura y eficacia dependen de semillas, formato, instrumentación y oráculo. Ejecutar límites autorizados; no extrapolar «sin crash» a seguridad. | S19 / M08–M09, M15 |
| T-AD06 — Differential testing | Comparar resultados observables de implementaciones/versiones independientes para entradas equivalentes bajo semántica, precisión y configuración iguales; normalizar diferencias permitidas. | La discrepancia no identifica el componente incorrecto; un error común no se detecta. Triangular con especificación o tercer oráculo. | S07, S15 (problema de oráculo) / E07 |
| T-AD07 — Testing aleatorio/estadístico | Generar muestras según perfil operacional o distribución explícita; fijar unidades, semillas, independencia y estimador; estimar tasa e intervalo si procede. | Distribución no representativa, dependencias y muestra pequeña; distinguir aleatorio para explorar vs inferencia poblacional. | S20, S17 / M15, M30 / E14 |
| T-AD08 — Inyección de fallos | Inducir fallos controlados en dependencias, datos, recursos o comunicación; validar propagación, degradación, alarmas, recuperación e invariantes. | Alta necesidad de control, limpieza y observabilidad; establecer abortos, aislamiento y autorización. | S04, S22 / M26 / E09 |
| T-AD09 — Chaos Engineering | Formular hipótesis cuantitativa de estado estable, grupo/control o línea base, perturbación realista, radio de impacto limitado, criterios de parada y recuperación. | Experimento sistémico de resiliencia, no simple inyección sin hipótesis. No ejecutar en producción sin autorización y guardarraíles. | S22 / E09 |
| T-AD10 — Concurrencia y planificación de ejecuciones | Diseñar intercalados, eventos simultáneos, ordenamientos, tiempos de espera y pruebas repetidas bajo control del planificador cuando sea posible; oráculos de atomicidad, idempotencia, seguridad de estado y progreso. | Combinatoria y no determinismo; no confundir espera fija con sincronización; repetir y registrar reproducción, sin afirmar exhaustividad. | S04, S07 / E09 |
| T-AD11 — Pruebas de contrato e interfaces | Derivar invariantes de esquema, semántica, pre/postcondiciones, errores, compatibilidad de versiones y expectativas entre consumidor/proveedor; incluir verificación de ambos lados. | Contrato sintáctico no garantiza semántica de negocio ni resiliencia real; integración y E2E complementan. | S06, S07 / E08 |
| T-AD12 — Reconciliación e invariantes de datos | Comparar origen/destino, claves, multiplicidades, precisión, reglas de transformación y balances; fijar ventana y semántica de ausencia/duplicación. | Conteos o checksums aislados pueden ocultar pérdidas/duplicados compensados. Controlar consistencia temporal y datos sensibles. | S07, S12 (modelo de calidad, alcance) / M33 / E11 |

**Caja gris:** acceso parcial a arquitectura, trazas, datos o interfaces internas; permite diseñar con información interna sin convertir automáticamente los casos en caja blanca. **Testing basado en riesgos:** estrategia de asignación de pruebas y esfuerzo, no técnica única; aplica cualquiera de las anteriores y deja riesgo residual documentado (S05; DOC-02).

## 7. Niveles, objetivos y oráculos por contexto

### 7.1 Niveles de prueba

| Nivel o alcance | Base típica | Qué comprobar | Complemento |
|---|---|---|---|
| Componente/unitario | Función, clase, módulo, componente, contrato local | Reglas, errores, invariantes, decisiones, efectos locales | Dobles donde sean útiles, estructura y propiedades; integrar dependencias reales selectivamente. |
| Integración de componentes | Conexiones dentro del producto | Datos, orden, transacciones, errores, dependencias reales o simuladas | T-AD11, T-AD08, T-BB04. |
| Sistema | Requisitos del sistema completo | Comportamiento funcional y características de calidad en contexto | EP, DT, ST, rendimiento, seguridad, accesibilidad. |
| Integración de sistemas | Contratos e interacciones externas | Compatibilidad, secuencias, eventos, idempotencia, tiempo, errores | Contratos en ambos lados, sandbox autorizado, escenarios reales selectivos. |
| Aceptación | Objetivos de negocio/usuario/operación, criterios acordados | Adecuación al uso previsto, riesgos y condiciones de aceptación | T-EX04, T-BB06; decisión de interesados. |
| E2E (alcance, no lista rígida de niveles) | Flujo completo desde origen a resultado de negocio | Resultado global, dependencias, recuperación | Pocos recorridos de alto valor; no sustituir cobertura específica en niveles menores. |

### 7.2 Tipos y objetivos

| Tipo / finalidad | Evidencia principal | Diseño y advertencia |
|---|---|---|
| Funcional | Resultados/efectos según requisitos | EP, BVA, DT, ST, escenarios, propiedades. |
| Confirmación | Corrección concreta reproducida y verificada | Reejecutar escenario fallido y casos próximos; no equivale a regresión. |
| Regresión | No degradación indeseada tras cambio | Seleccionar por impacto, criticidad y dependencias; suites repetibles, no solo reejecución total. |
| Smoke / sanity | Viabilidad inicial o comprobación focalizada | Convenciones de equipo: definir alcance y gate; pasar no acredita calidad completa. |
| Rendimiento | Latencia, rendimiento (throughput), error, saturación, recursos | Perfil, carga, estrés, pico, volumen, resistencia (soak), escalabilidad; controlar warm-up, datos, hardware, concurrencia, errores y ventanas. M24–M25. |
| Seguridad | Requisitos de control, amenazas, evidencias de verificación | S19, S23, S24; autenticación, autorización, límites de confianza, entradas, dependencias y datos; pruebas autorizadas únicamente; combinar estático/dinámico/manual. |
| Accesibilidad | Criterios de éxito aplicables y evidencia individual | S25, ámbitos web, nivel/versiones; automatización + teclado, tecnologías de asistencia y evaluación humana. No confundir porcentaje de chequeos con conformidad. |
| Usabilidad y experiencia | Eficacia/eficiencia del usuario y valoración contextual | Tareas y participantes representativos, criterios, consentimiento, método de medición; distinguir calidad en uso de producto (S12/S13). |
| Compatibilidad e interoperabilidad | Matriz de plataformas/configuración, semántica y contratos | T-BB05 con restricciones, T-AD11, E2E; explicitar combinaciones válidas. |
| Fiabilidad, disponibilidad y resiliencia | Tasa de fallos, continuidad de servicio y conservación de invariantes | Perfil operacional, T-AD07/08/09/10, observabilidad; disponibilidad depende del SLI y ventana. |
| Recuperación y continuidad | RTO/RPO reales, integridad restaurada y reconciliación | Backup/restore, failover/failback, redundancia, pérdida definida; pruebas autorizadas y entorno aislado. |
| Instalación, actualización y configuración | Estado final, compatibilidad, rollback, valores por defecto | Estados, particiones de versiones/configuración, contratos. No omitir migración parcial o interrupción. |
| Migración y ETL/ELT | Claves, conteos, integridad, reglas, distribución, linaje y ventanas | T-AD12, DT, EP, propiedades, reconciliación. Muestreo complementa, no sustituye invariantes globales donde son factibles. |
| Concurrencia/consistencia | Seguridad de estado, progreso, sincronización, unicidad | T-AD10, T-BB04, propiedades, fallos; definir modelo de consistencia. |
| Datos | Validez, completitud, unicidad, exactitud, consistencia y frescura según regla | T-BB01/02, PBT, reconciliación; medir sobre población y versión definidas. |
| IA/ML/LLM/agentes | Comportamiento probabilístico, calidad, riesgo, robustez, seguridad y control de acciones | S27–S29; datasets versionados, particiones sin contaminación, evaluación por segmentos, adversarial autorizado, repetición, calibración de rúbrica y evaluación humana; no reducir a exact match. |

### 7.3 Patrones de sistemas (sin dependencia tecnológica)

| Contexto | Prioridades y técnicas |
|---|---|
| Web, móvil, escritorio | Interacción, navegación, teclado/lector cuando aplique, permisos, sesión, conectividad, compatibilidad; EP/BVA/DT/ST; pairwise por configuración; experiencia en contexto. |
| APIs y contratos | Esquemas y semántica, status/errores, límites, autenticación/autorización, idempotencia, versionado; T-AD11, EP, fuzz bajo autorización. |
| Monolitos y legacy | Caracterizar comportamiento observable existente antes de cambiarlo; golden master revisado e independiente donde sea posible; análisis de impacto, pruebas alrededor de seams, regresión focalizada y extracción de reglas. |
| Distribuidos/microservicios/eventos | Contratos, duplicación, desorden, retraso, límites de reintento, consistencia eventual, observabilidad distribuida y fallos; no asumir entrega exactamente una vez o reloj global. |
| Cloud/serverless | Configuración, identidades, cuotas, cold/warm, dependencia gestionada, escalado/coste, reproducibilidad y aislamiento por entorno; medir perfil realista sin requerir proveedor. |
| Base de datos y ETL/ELT | Restricciones, transacciones y aislamiento, rollback, migración, calidad, reconciliación, integridad temporal y linaje; anonimizar o sintetizar. |
| IA generativa y agentes | Separar modelo, datos/retrieval, orquestación, herramientas y resultado global; probar abstención, fundamentación, sesgo, privacidad, acciones autorizadas y manejo de instrucciones no confiables; simular herramientas, efectos y fallos; pruebas repetidas por configuración; decisión humana en acciones críticas. |

## 8. Estrategia, diseño para automatización y operación continua

- **TDD:** ciclos cortos de prueba que falla por motivo esperado, implementación mínima y refactorización; práctica de diseño, no garantía de cobertura global.
- **ATDD/BDD:** acuerdo temprano sobre aceptación y comportamiento; ejemplos explícitos y conversación con interesados. Distinguir lenguaje de especificación de herramienta de automatización.
- **Agile, DevOps/DevSecOps y Continuous Testing:** integrar evidencias de riesgo y calidad durante cambios, no solo al final. Shift left enfatiza prevención y realimentación temprana; shift right aporta señales operativas, experimentos controlados y validación en uso, sin usar producción indiscriminadamente.
- **Distribución por niveles:** preferir pruebas rápidas y focalizadas en niveles bajos cuando observen el riesgo; usar integración/contratos y E2E donde sean necesarios. Pirámide, trofeo u otras representaciones son heurísticas, no porcentajes universales.
- **Dobles de prueba:** dummy (rellena un parámetro), stub (respuestas controladas), fake (implementación simplificada funcional), spy (registra interacciones), mock (verifica expectativas de interacción). La terminología puede variar; explicitar uso. Sobreutilizar dobles acopla a implementación y oculta integración; complementar contrato/realidad.
- **Entornos y datos:** versionar configuración, dependencias, reloj, semillas, dataset y estado inicial. Preparar limpieza/restauración, aislar causalidad y proteger información. Virtualización de servicios ayuda cuando no hay dependencia real disponible, pero requiere comprobar fidelidad.
- **Flakiness:** ante resultados inconsistentes con condiciones comparables, registrar entorno y repetición, preservar primer resultado y analizar causa (orden, concurrencia, tiempo, recursos, datos, dependencias, prueba). Cuarentena limitada y propietaria, con plan de corrección; reintentar no transforma automáticamente un fallo en pase fiable.
- **Automatización:** valorar criticidad, frecuencia, coste, oráculo, estabilidad y tiempo de realimentación. Revisar calidad de código y pruebas (aserciones, determinismo, independencia, repetibilidad, mantenimiento) y medir con DOC-03.

Referencias de base: S01, S02, S05, S06, S07, S19. No se prescribe lenguaje, framework, runner ni proveedor.

## 9. Extensión y gobierno del catálogo

Para incorporar una técnica, asignar ID estable e indicar: clasificación; problema; precondiciones/testabilidad; base de diseño; elementos de cobertura; algoritmo/procedimiento; oráculos; coste y fallos detectables; limitaciones y alternativas; nivel/tipo compatible; métrica; referencias verificadas; ejemplo. Distinguir técnica de tipo/objetivo/práctica. Revisar el mapa DOC-02 y añadir obligaciones a DOC-03 solo cuando exista definición operativa defendible.

**Siguiente paso:** DOC-02 convierte esta taxonomía en decisiones trazables; DOC-03 cuantifica las obligaciones; DOC-04 aporta plantillas; DOC-05 ilustra su aplicación. 
