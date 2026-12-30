# Ayuda operativa — software-testing

**Versión de la Skill:** 1.0 · **Base metodológica:** Prompt maestro V9 + DOC-00 a DOC-05 (corte documental 2026-12-27).  
**Propósito:** orientar el uso de la Skill en Codex sin iniciar tareas, cambios ni pruebas automáticamente.

## 1. Empezar

Invocar explícitamente la Skill en una sesión de Codex en la que esté disponible:

```text
$software-testing ayuda
```

En Codex CLI/extensión IDE, usar el selector `/skills` o escribir `$` para seleccionar la Skill (cuando la superficie lo admita). En una interfaz gráfica, utilizar su selector de Skills. Una invocación es una instrucción conversacional, no un comando de shell ni una opción `--help`. La posible activación implícita depende del contexto y la interfaz; preferir mención explícita cuando se requiera aplicar esta metodología.

La Skill es reutilizable y no sustituye las instrucciones propias de cada repositorio. Abrir la carpeta/entorno de trabajo adecuado con permisos y dependencias; no asumir que repositorios o archivos que no estén disponibles son accesibles. Para trabajar solo con conceptos o ejemplos, no se necesita repositorio.

### Instalación y portabilidad (referencia para entornos locales)

Consultar la documentación oficial [Build skills](https://learn.chatgpt.com/docs/build-skills) y [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Cuando se disponga de los archivos de la Skill, una copia personal local puede vivir en `~/.agents/skills/software-testing/`; una copia para un repositorio, en `.agents/skills/software-testing/`. Mantener `SKILL.md`, `agents/openai.yaml` y `references/` juntos. No colocar los seis documentos en un AGENTS.md ni duplicar indiscriminadamente una Skill personal y otra de repositorio con el mismo nombre. En entornos gestionados, verificar disponibilidad en su selector de Skills; si una instalación confirmada no aparece aún, refrescar o reabrir la vista de Skills. No prometer disponibilidad en otra máquina, cuenta o entorno remoto si no se comprobó.

## 2. Elegir modo y formular la tarea

| Modalidad | Solicitud de ejemplo |
|---|---|
| Formación y técnica | `$software-testing Explica cuándo combinar MC/DC con testing de mutación y muestra un ejemplo genérico.` |
| Diseño funcional | `$software-testing Deriva particiones, valores límite y tabla de decisión de estas reglas de negocio. Calcula cobertura de diseño; no implementes ni ejecutes pruebas.` |
| Auditoría de código | `$software-testing Audita las pruebas del módulo de pedidos en este repositorio. Solo lectura, sin ejecutar ni modificar archivos. Prioriza riesgos y hallazgos verificables.` |
| Estrategia | `$software-testing Produce un plan de pruebas basado en riesgos para la versión actual. Justifica técnicas, niveles, criterios de entrada/salida y riesgo residual.` |
| Implementación | `$software-testing Implementa los casos aprobados para el módulo de reservas usando el motor existente. No toques código productivo; ejecuta las pruebas focalizadas si el entorno lo permite.` |
| Ejecución | `$software-testing Ejecuta la suite de regresión pertinente e informa comandos, fallos, evidencias, recuentos y cobertura realmente medida.` |
| Diagnóstico | `$software-testing Investiga el fallo de este caso y determina si es preexistente, de producto, de prueba o del entorno. No modifiques archivos.` |
| Calidad específica | `$software-testing Diseña un experimento de rendimiento en entorno de ensayo autorizado, con perfil de carga, oráculo, métricas, abortos y criterio de éxito. No lo ejecutes.` |
| Evaluación de IA | `$software-testing Diseña una evaluación por riesgo de este agente con herramientas simuladas, rúbrica, datasets, oráculos, repetición y límites.` |
| Mejora | `$software-testing Evalúa la sostenibilidad de esta suite y propone mejoras de cobertura, aserciones, flakiness y coste, priorizadas.` |

Una petición breve basta para una pregunta concreta. Para tareas complejas, facilitar el objetivo, alcance, requisitos/versión, restricciones, modo (analizar/diseñar/implementar/ejecutar), evidencia esperada y límites de edición/ejecución. Es posible referirse a DOC-02, M07 o P14 cuando se quiera exigir un criterio específico.

## 3. Flujo recomendado de un trabajo en repositorio

1. **Análisis:** pedir una auditoría de solo lectura y facilitar documentación del producto. Resultado: carencias, riesgos y base de pruebas.
2. **Diseño:** pedir técnicas, obligaciones, casos y oráculos. Resultado: plan o suite de diseño, con cobertura sobre el modelo, supuestos y exclusiones.
3. **Implementación:** aprobar alcance de cambios; pedir pruebas con framework existente, mínimos cambios y sin alterar código productivo salvo autorización. Resultado: archivos y diffs concretos.
4. **Verificación:** ejecutar pruebas focalizadas y validación ampliada pertinente solo en entorno autorizado. Resultado: evidencia real, comandos, errores y métricas disponibles.
5. **Decisión y mejora:** pedir informe de resultados, riesgos pendientes y acciones priorizadas; reevaluar con los responsables. Resultado: recomendación técnica trazable, no aceptación automática.

En una única petición se pueden combinar fases si el usuario define su alcance y límites. Si faltan permisos, herramientas o datos, informar de lo bloqueado y alternativas. No afirmar que una prueba fue ejecutada si solo se diseñó o revisó.

## 4. Mapa de recursos

| Pregunta | Documento |
|---|---|
| ¿Qué fuente respalda esto y con qué edición? | DOC-00: 30 fuentes, naturaleza, evidencia y fecha de corte. |
| ¿Qué técnica existe y cuáles son sus límites? | DOC-01: 32 técnicas/enfoques identificados y ámbitos conexos. |
| ¿Qué técnica me conviene y por qué? | DOC-02: 15 reglas de selección, riesgo y combinación. |
| ¿Qué cobertura o resultado se puede afirmar? | DOC-03: 37 métricas e indicadores con denominadores y límites. |
| ¿Qué entregable necesito y en qué formato? | DOC-04: 15 plantillas, trazabilidad y campos adaptables. |
| ¿Cómo se aplica el método a un problema concreto? | DOC-05: 15 ejemplos sintéticos resueltos; no son ejecuciones de tu sistema. |

Los seis documentos son referencias metodológicas originales, no copias completas de las normas citadas. Para conformidad o cambios de versión se requiere consultar la fuente aplicable. La Skill no convierte un umbral de ejemplo en una exigencia del proyecto.

## 5. Preguntas frecuentes y problemas habituales

| Situación | Respuesta o acción |
|---|---|
| No encuentro la Skill en la lista | Confirmar que está instalada y disponible en la sesión/entorno correspondiente. Refrescar o reabrir la vista de Skills; invocarla por su nombre cuando el selector la muestre. No asumir sincronización local/remota. |
| Quiero que solo explique una técnica | Especificar “explica” o “diseña, sin ejecutar”. No es necesario abrir ni modificar código. |
| Codex no puede ejecutar las pruebas | Comprobar instrucciones, dependencias, entorno y permisos. Identificar el bloqueo, conservar errores y proporcionar comandos descubiertos o pasos propuestos, sin fingir resultados. |
| El sistema contiene datos o accesos sensibles | No incluir secretos ni datos reales innecesarios. Usar datos sintéticos o anonimizados y entornos controlados. La Skill no otorga permisos adicionales. |
| La prueba falla | Registrar resultado real y causa confirmada o hipótesis. Diferenciar defecto, problema de prueba/oráculo, entorno y preexistencia. No ajustar expectativas para forzar un pase. |
| Tengo 100% de cobertura | Identificar criterio, universo, variante y evidencia. Revisar fuerza de aserciones, riesgo, comportamiento, interacciones y cobertura no medida. |
| Quiero aplicarla en distintas tecnologías | Mantener la Skill común y colocar convenciones, comandos y restricciones propios en AGENTS.md de cada repositorio. |
| Quiero validar si la Skill funciona bien | Ejecutar pruebas de evaluación independientes con solicitudes representativas, resultados esperados y criterios de aceptación fuera de la Skill. No incorporar la batería/rúbrica al material usado por la Skill. |

## 6. Revisión y mantenimiento

Las referencias y fórmulas tienen versión/corte identificados. Revisar fuentes vivas y aplicabilidad cuando cambien requisitos, normas, versiones o tecnologías; registrar cambios metodológicos y volver a evaluar el comportamiento con tareas independientes. Separar la documentación del proyecto de las referencias comunes. No añadir normas sin permiso de uso ni afirmar conformidad sin acceso al texto aplicable. Para dudas de operación de Codex, consultar sus guías oficiales citadas en la sección 1.
