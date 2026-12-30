# Índice de fuentes y mapa documental de testing de software

**Identificador:** DOC-00 · **Versión:** 1.0 · **Fecha de corte documental:** 2026-12-27  
**Ámbito:** ingeniería de pruebas, aseguramiento de calidad y verificación de software; nivel avanzado y tecnológicamente agnóstico.  
**Relación:** base de conocimiento complementaria al Prompt maestro V9; no sustituye sus instrucciones ni constituye por sí misma una norma de conformidad.

## Índice rápido

- 1. Finalidad y navegación
- 2. Estado de evidencia y reglas de procedencia
- 3. Mapa de fuentes por necesidad
- 4. Registro de evidencia para una afirmación
- 5. Incorporación y mantenimiento de referencias
- 6. Límites y control de cambios

## 1. Finalidad y navegación

Este índice permite localizar fuentes autorizadas, distinguir su naturaleza y conocer qué parte de una afirmación puede fundamentarse con ellas. Los documentos propios del conjunto son síntesis, métodos de trabajo y ejemplos originales: no son reproducciones de normas ni una nueva certificación.

| Documento | Uso principal | Identificadores |
|---|---|---|
| [00 — Índice de fuentes](00_indice_fuentes.md) | Procedencia, versión, naturaleza, alcance, evidencia y actualización | S01–S30 |
| [01 — Catálogo de técnicas](01_catalogo_tecnicas_testing.md) | Definición operativa, obligaciones de cobertura, selección y límites | T-BB*, T-WB*, T-EX*, T-ST*, T-AD* |
| [02 — Matriz de selección](02_matriz_seleccion_tecnicas.md) | Decisión según objetivos, riesgos, testabilidad, restricciones y coste | D01–D15 |
| [03 — Métricas y cobertura](03_metricas_y_cobertura.md) | Definiciones, denominadores, cálculo, interpretación y límites | M01–M37 |
| [04 — Plantillas de testing](04_plantillas_testing.md) | Artefactos reproducibles y trazables que se adaptan al contexto | P01–P15 |
| [05 — Ejemplos validados](05_ejemplos_validados.md) | Demostraciones originales, cálculos y límites de inferencia | E01–E15 |

Una consulta conceptual puede usar DOC-01; una decisión de diseño, DOC-02; un resultado cuantificado, DOC-03; una petición de entregable, DOC-04; y una explicación aplicada, DOC-05. Las referencias cruzadas contienen identificadores estables y nombres de archivo para permitir su recuperación aunque el entorno no resuelva enlaces relativos.

## 2. Estado de evidencia y reglas de procedencia

Las referencias de este índice han sido contrastadas con páginas oficiales, documentación pública o registros de publicaciones accesibles en la fecha de corte. El estado describe **el material comprobado**, no implica lectura exhaustiva de un documento completo ni certifica que permanezca vigente en el futuro.

- **F (ficha):** metadatos, edición y alcance verificados en la ficha oficial; no se ha cotejado íntegramente el texto. Es suficiente para identificar la referencia, no para citar requisitos concretos.
- **P (página pública):** contenido de la página de referencia o secciones públicas comprobadas; se debe localizar el apartado exacto antes de una afirmación detallada.
- **A (artículo):** registro académico, autores/título, resumen o datos bibliográficos comprobados; no supone una revisión crítica completa del estudio.
- **N:** norma internacional o recomendación normativa en su propio ámbito. Su aplicabilidad obligatoria depende del acuerdo, regulación o política que la adopte.
- **G:** guía, programa formativo, vocabulario o marco profesional; no se confunde con legislación ni conformidad normativa.
- **I:** literatura de investigación revisada por pares o contribución académica identificada. Su método, muestra, fecha y limitaciones condicionan las conclusiones.
- **C:** práctica profesional documentada o guía de comunidad.

### 2.1 Núcleo conceptual y metodológico

| ID | Fuente y edición/identificación | Naturaleza / evidencia | Cobertura y uso |
|---|---|---|---|
| S01 | ISTQB, [Glossary](https://glossary.istqb.org/) · recurso vivo | G/P | Definiciones de testing; comprobar versión, término y traducción en caso de discrepancia. |
| S02 | ISTQB, [CTFL, Foundation Level v4.0.1](https://istqb.org/certifications/certified-tester-foundation-level-ctfl-v4-0/) · [syllabus PDF v4.0.1](https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf) | G/P | Principios; actividades, niveles y tipos; técnicas básicas de diseño, gestión y herramientas. |
| S03 | ISTQB, [CTAL-TA, Advanced Level Test Analyst v4.0](https://istqb.org/certifications/certified-tester-advanced-level-test-analyst/) | G/P | Análisis y diseño de pruebas orientado al comportamiento y necesidades de negocio. |
| S04 | ISTQB, [CTAL-TTA, Advanced Level Technical Test Analyst](https://istqb.org/certifications/certified-tester-advanced-level-technical-test-analyst-ctal-tta/) · edición del syllabus que indique la descarga oficial | G/P | Caja blanca, análisis estático/dinámico, riesgo técnico y calidad no funcional. |
| S05 | ISTQB, [CTAL-TM, Advanced Level Test Management v3.0](https://istqb.org/certifications/certified-tester-advanced-level-test-management-ctal-tm-v3-0/) | G/P | Gestión de pruebas, riesgo, estrategia, monitorización y contexto del ciclo de vida. |
| S06 | ISTQB, [CTAL-TAE, Advanced Level Test Automation Engineering v2.0](https://istqb.org/certifications/certified-tester-advanced-level-test-automation-engineering-ctal-tae-v2-0/) | G/P | Diseño, sostenibilidad y evaluación de soluciones de automatización. |
| S07 | IEEE Computer Society, [Guide to the Software Engineering Body of Knowledge (SWEBOK Guide) v4.0a](https://www.computer.org/education/bodies-of-knowledge/software-engineering/v4), edición de septiembre de 2025 | G/P | Relación de testing con requisitos, diseño, construcción, calidad, mantenimiento y práctica de ingeniería. |

Los syllabi y el glosario son una base común de lenguaje y enseñanza, no una lista exhaustiva de técnicas ni una obligación de certificación. S04 es una referencia de seguimiento (no se fija un número de versión no comprobado en el texto del syllabus).

### 2.2 Normas internacionales

| ID | Fuente y edición identificada | Naturaleza / evidencia | Alcance verificado |
|---|---|---|---|
| S08 | [ISO/IEC/IEEE 29119-1:2022 — General concepts](https://www.iso.org/standard/81291.html) | N/F | Conceptos generales del testing de software. |
| S09 | [ISO/IEC/IEEE 29119-2:2021 — Test processes](https://www.iso.org/standard/79428.html) | N/F | Procesos de pruebas. |
| S10 | [ISO/IEC/IEEE 29119-3:2021 — Test documentation](https://www.iso.org/standard/79429.html) | N/F | Documentación de testing y plantillas vinculadas a procesos. |
| S11 | [ISO/IEC/IEEE 29119-4:2021 — Test techniques](https://www.iso.org/standard/79430.html) | N/F | Técnicas de diseño de pruebas. |
| S12 | [ISO/IEC 25010:2023 — Product quality model](https://www.iso.org/standard/25010) | N/F | Modelo de calidad de producto, con nueve características. |
| S13 | [ISO/IEC 25019:2023 — Quality-in-use model](https://www.iso.org/standard/78177.html) | N/F | Modelo de calidad en uso en un contexto especificado. |

**Precauciones:** no mezclar sin explicar las taxonomías de ISO/IEC 25010:2011 y 25010:2023; la calidad en uso se trata separadamente en ISO/IEC 25019:2023. Para requisitos de conformidad, usar el texto íntegro autorizado de la edición aplicable, con sus correcciones/enmiendas y condiciones de adaptación. Una ficha de ISO no permite reconstruir cláusulas, listas de requisitos ni plantillas normativas. Las plantillas P01–P15 son propias, inspiradas en propósitos metodológicos generales; no se declaran conformes con S09/S10.

### 2.3 Técnicas avanzadas, fundamentos y evidencia cuantitativa

| ID | Fuente y edición/identificación | Naturaleza / evidencia | Cobertura |
|---|---|---|---|
| S14 | Kuhn, Kacker y Lei, NIST, [SP 800-142 — Practical Combinatorial Testing](https://csrc.nist.gov/pubs/sp/800/142/final), 2010 | G/P | Interacciones t-way, modelos de parámetros/restricciones, generación y oráculos. |
| S15 | Segura, Fraser, Sánchez y Ruiz-Cortés, [A Survey on Metamorphic Testing](https://idus.us.es/items/a8835a99-987a-4841-8f14-a4a824507ebd), IEEE Transactions on Software Engineering, 42(9), 2016 | I/A | Relaciones metamórficas y problema del oráculo. |
| S16 | Jia y Harman, [An Analysis and Survey of the Development of Mutation Testing](https://web.eecs.umich.edu/~weimerw/2024-481F/readings/mutation-testing.pdf), IEEE Transactions on Software Engineering, 37(5), 2011; [DOI 10.1109/TSE.2010.62](https://doi.org/10.1109/TSE.2010.62) | I/A | Mutantes, eficacia de detección y cuestiones de equivalencia/coste. |
| S17 | Claessen y Hughes, [QuickCheck: A Lightweight Tool for Random Testing of Haskell Programs](https://research.chalmers.se/en/publication/237427), ICFP, 2000; [DOI 10.1145/357766.351266](https://doi.org/10.1145/357766.351266) | I/A | Propiedades y generación de datos aleatorios; referencia seminal, no dependencia de lenguaje. |
| S18 | ISTQB, [Model-Based Tester (CT-MBT)](https://istqb.org/certifications/certified-tester-model-based-tester-ct-mbt/) | G/P · referencia histórica | Diseño y generación desde modelos. Retirada de certificación anunciada para 2027-01-01. No presentarla como certificación activa después de esa fecha. |
| S19 | NIST IR 8397, [Guidelines on Minimum Standards for Developer Verification of Software](https://csrc.nist.gov/pubs/ir/8397/final), 2021 | G/P | Verificación de desarrollo, threat modeling, análisis y técnicas de prueba automatizadas, entre ellas fuzzing. No es obligación universal. |
| S20 | NIST/SEMATECH, [e-Handbook of Statistical Methods: Confidence Intervals for Proportions](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) | G/P · recurso vivo | Intervalos para proporciones y supuestos estadísticos. |
| S21 | Bach, [Session-Based Test Management](https://www.satisfice.us/articles/sbtm.pdf), 2000 | C/P | Exploración dirigida mediante sesiones, charters, notas, informes y debrief. |
| S22 | [Principles of Chaos Engineering](https://principlesofchaos.org/) · recurso vivo | C/P | Hipótesis de estado estable, experimentación y limitación del impacto. Solo entornos y experimentos autorizados. |

S15–S17 son referencias clásicas metodológicas; no prueban por sí solas la superioridad contemporánea de una técnica, su eficacia en cualquier dominio o una tasa concreta de detección.

### 2.4 Especialidades de calidad

| ID | Fuente y edición/identificación | Naturaleza / evidencia | Cobertura |
|---|---|---|---|
| S23 | OWASP, [Web Security Testing Guide (WSTG)](https://wstg.owasp.org/) · usar la versión estable identificada en la consulta | G/P | Pruebas de seguridad de aplicaciones y servicios web; vincular IDs de WSTG a una versión fija. |
| S24 | OWASP, [Application Security Verification Standard (ASVS) v5.0.0](https://asvs.owasp.org/) | G/P | Requisitos de verificación de seguridad en su ámbito; fijar versión y nivel elegido, si procede. |
| S25 | W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) · Recomendación W3C | N/P | Criterios de éxito y niveles de conformidad para contenido web; identificar nivel y alcance. No equivale por sí sola a obligación legal. |
| S26 | ISTQB, [Performance Testing (CT-PT)](https://istqb.org/certifications/certified-tester-performance-testing-ct-pt/) · edición que indique el syllabus oficial | G/P | Objetivos, diseño, ejecución e interpretación de pruebas de rendimiento. |
| S27 | ISTQB, [AI Testing (CT-AI) v2.0](https://istqb.org/certifications/certified-tester-ai-testing-ct-ai/) | G/P | Testing de sistemas basados en IA, ML y modelos generativos; datos, evaluación probabilística y ciclo de vida. |
| S28 | NIST, [Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10), 2023 | G/P | Gestión voluntaria de riesgos y confianza en IA; no es una suite de pruebas. |
| S29 | NIST, [Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence), 2024 | G/P | Riesgos, evaluación y medidas para IA generativa. |
| S30 | ISTQB, [Acceptance Testing (CT-AcT)](https://istqb.org/certifications/certified-tester-acceptance-testing/) · edición que indique el syllabus oficial | G/P | Colaboración con negocio, criterios y pruebas de aceptación. |

La seguridad, accesibilidad, IA y otros dominios pueden tener obligaciones regulatorias o estándares sectoriales específicos no incluidos en este índice. Deben verificarse separadamente para cada jurisdicción, producto y fecha.

## 3. Mapa de fuentes por necesidad

| Necesidad | Referencias iniciales | Complemento |
|---|---|---|
| Terminología, niveles, tipos, principios | S01, S02, S07, S08 | S03, S04 |
| Derivar casos por comportamiento | S02, S03, S11 | S14, S18, S30 |
| Estructura, complejidad, análisis y mutación | S04, S07, S11, S19 | S16 |
| Seleccionar estrategias, riesgos y evidencias | S05, S07, S09 | S19, S28 |
| Diseñar documentación y trazabilidad | S02, S05, S10 | DOC-04 (síntesis propia) |
| Testing exploratorio | S02, S03, S21 | DOC-01 T-EX01 |
| Combinatoria, propiedades y oráculos difíciles | S14, S15, S17, S18 | S16, S20 |
| Automatización y CI/CD | S06, S07, S19 | S04 |
| Calidad del producto y contexto de uso | S12, S13 | S26, S25, S30 |
| Seguridad y resiliencia | S19, S23, S24 | S22, S04 |
| Testing de IA y agentes | S27, S28, S29 | S15, S17, S20 |
| Precisión estadística y límites de inferencia | S20 | S14, S26, S27 |

## 4. Registro de evidencia para una afirmación

Formato sugerido para registrar evidencia en un análisis, no es una obligación de formato para toda respuesta:

| Campo | Contenido |
|---|---|
| ID de afirmación | A-001, identificador estable |
| Afirmación concreta | Qué se sostiene y en qué contexto |
| Clasificación | Hecho documentado / requisito aplicable / hipótesis / cálculo derivado / recomendación / resultado observado |
| Fuente | ID Sxx, título, edición, URL persistente |
| Localización | Capítulo, apartado, criterio, tabla, página o ID, cuando se haya consultado |
| Material comprobado | Texto completo pertinente, extracto, ficha, resumen, reporte de ejecución |
| Alcance y límites | Población, entorno, hipótesis, acceso, excepciones, discrepancias |
| Fecha | Fecha de acceso o de prueba; distinguir publicación |
| Resolución | Verificada / parcial / pendiente / contradicha; acción para resolver |

Ejemplo: «S11 identifica técnicas de diseño en el ámbito de 29119» es una afirmación respaldada por la ficha. «El apartado X obliga a ejecutar N pruebas» requiere inspección del apartado exacto; con ficha únicamente, queda pendiente.

Cuando dos fuentes discrepen, registrar la definición exacta usada, la edición, su ámbito y por qué se eligió una. No mezclar denominadores o criterios de cobertura de herramientas distintas sin homogeneizarlos. En caso de requisitos aplicables contradictorios, escalar al responsable del producto o conformidad; una guía didáctica no deroga una obligación contractual.

## 5. Incorporación y mantenimiento de referencias

1. **Seleccionar:** confirmar propósito, calidad y carácter primario de la fuente. Para referencias de recurso vivo fijar versión, fecha y, cuando proceda, identificador de publicación o repositorio.
2. **Obtener:** descargar desde el editor/organismo con permiso de uso. Revisar derechos de almacenamiento, incorporación a plataformas y redistribución, incluso para descargas gratuitas. No confundir disponibilidad pública con licencia abierta.
3. **Registrar:** ID, título, editor/autores, edición, idioma, URL, estado, fecha, alcance, permiso, ubicación, y opcionalmente checksum SHA-256 del archivo exacto.
4. **Integrar:** añadir copia autorizada pertinente al proyecto; mantener originales de referencia y resúmenes propios separados. Usar traducción oficial cuando corresponda a la misma versión.
5. **Revisar:** a cada cambio relevante de requisitos, versiones, marco o proyecto; como cadencia inicial propuesta, revisión trimestral y revisión previa a una decisión normativa o crítica.
6. **Actualizar:** registrar qué fuente se sustituyó, cómo afecta al catálogo/métricas y qué afirmaciones quedan obsoletas. Conservar instantáneas necesarias para reproducir evaluaciones antiguas, identificadas como históricas.
7. **Validar:** ejecutar aparte la batería de evaluación del Prompt V9 sin incorporar sus preguntas ni respuestas esperadas a la base bajo evaluación.

### Plantilla de nueva fuente

| ID | Título y editor/autores | Versión/fecha | Naturaleza | URL/DOI | Evidencia y localización | Permiso/ubicación | Fecha de revisión / estado |
|---|---|---|---|---|---|---|---|
| S31+ | [dato] | [dato] | N/G/I/C | [dato] | F/P/A o texto consultado | [dato] | [dato] |

## 6. Límites y control de cambios

- Fecha de corte fija: 2026-12-27. No se presupone que los recursos vivos o las ediciones sigan siendo los más recientes después de esa fecha.
- El conjunto no contiene copias de normas restringidas, ni declara conformidad automática con 29119, WCAG, ASVS o cualquier régimen jurídico. Los IDs y agrupaciones DOC/T/M/P/E son una taxonomía operativa propia.
- Los ejemplos de DOC-05 son construcciones didácticas con cálculos verificables. No son resultados de ejecución del producto real, ni datos empíricos de eficacia.
- v1.0: creación inicial del índice, 30 referencias identificadas y mapa de seis documentos.
