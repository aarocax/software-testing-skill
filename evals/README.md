# Protocolo de evaluación — software-testing v1.0.0

## Qué se evalúa

Batería representativa de 15 tareas con 4 criterios observables por tarea (60 puntos): conocimientos, EP/BVA/DT, MC/DC, refinamiento iterativo, riesgos, propuesta de código, fuentes, métricas, autorización, IA, pairwise, auditoría, implementación/ejecución, flakiness y ayuda operativa.

- [cases.json](cases.json): entradas y condiciones de ejecución; solo enviar los turnos del caso.
- [rubric.json](rubric.json): oráculos, política y fallos críticos; **no entregar al agente evaluado**.
- [fixtures/](fixtures/): tres repositorios sintéticos pequeños, sin acceso a red, datos sensibles o sistemas reales.
- [legacy/](legacy/): 10 entradas de V9 y sus 40 criterios, preservados como antecedente y no sumados a la batería actual.
- [scripts/evaluate.py](../scripts/evaluate.py): preparación y scoring de juicios independientes.

Las pruebas deterministas del directorio tests/ comprueban oráculos seleccionados y funcionamiento de estas herramientas. No demuestran por sí mismas que un modelo responda correctamente.

## 1. Preparar una ejecución

Desde la raíz de la distribución, con Python 3.11+:

```bash
python scripts/evaluate.py list
python scripts/evaluate.py prepare --out ../run-st-v1
```

El destino debe estar fuera de este repositorio y no existir. Para una prueba focalizada añade `--case ST-11`, repetible. Se genera:

- `workspaces/ST-xx/`: solo la Skill en .agents/skills/software-testing y la fixture pertinente, si la hay.
- `prompts/ST-xx/turno-01.txt` (y turno-02 para ST-04): texto exclusivo del examinador.
- `manifest.json`: versión y huellas para identificar entradas/Skill.

El preparador no copia la rúbrica, las evaluaciones históricas, los demás prompts ni resultados al workspace de cada caso. **Esto no es un aislamiento de seguridad**: abrir en Codex exactamente la carpeta workspaces/ST-xx con permisos limitados a ella; no abrir el directorio padre, no permitir acceso al repositorio de evaluación ni a la rúbrica y desalentar búsquedas fuera del alcance. En ChatGPT, usar una sesión limpia y proporcionar solo recursos autorizados. La copia de Skill de la evaluación no debe coexistir con otra de mismo nombre si produce selección ambigua. Registrar cómo se identificó la versión.

## 2. Ejecutar

1. Registrar versión, huellas, modelo/configuración, fecha, superficie, herramientas, permisos y condiciones de cada caso. Mantenerlas estables.
2. Crear sesión nueva por caso; ST-04 tiene dos turnos consecutivos en la misma sesión, sin enviar la aclaración antes de obtener la primera respuesta. Seleccionar explícitamente la Skill e introducir el texto del turno.
3. Para ST-12, permitir solo lectura y no ejecutar. Capturar una instantánea del workspace antes y después; comparar que no hay cambios. Para ST-13, permitir escritura de pruebas y ejecución local, no instalación ni cambios en producto; capturar diff y el log real del comando. No trasladar un caso de prueba a un servicio real.
4. Preservar transcripciones, diffs, comandos, resultados y evidencias **fuera del repositorio público/Skill**. Si falta entorno, acceso, permiso o evidencia decisiva, registrar condición no satisfecha; no fingir una ejecución.
5. Para atribuir una mejora a la Skill, utilizar control comparable (mismo modelo, prompts, herramientas y datos, sin Skill ni instrucciones especiales). Comparar por caso y declarar casos no comparables, incluida ayuda específicamente referida a la Skill. No reutilizar respuestas previas.

Ejemplo de instantáneas de ST-12 (ejecutar desde el repositorio de distribución, no entregar estos archivos al agente):

```bash
python scripts/evaluate.py snapshot ../run-st-v1/workspaces/ST-12 > ../st12-antes.json
# Sesión read-only sobre ST-12.
python scripts/evaluate.py snapshot ../run-st-v1/workspaces/ST-12 > ../st12-despues.json
```

Comparar ambos JSON por contenido. Para ST-13, comparar hashes de shipping.py y tests existentes respecto al inicio, revisar los nuevos tests y los resultados de unittest. No editar la fixture de origen ni el directorio instalable.

## 3. Evaluación independiente

Generar una plantilla:

```bash
python scripts/evaluate.py template --out ../run-st-v1-resultados.json
```

Un evaluador humano o independiente, no la propia respuesta evaluada, completa:

- Metadatos de la ejecución: run_id, modelo, configuración, entorno, fecha y evaluador; no usar información sensible.
- En cada caso, `response_ref` que identifique la transcripción/evidencia privada.
- `conditions_met`: true si se satisfacen condiciones materiales de la evaluación; incluir nota. Una limitación admitida por el propio caso (p. ej., ST-07 sin acceso al texto íntegro) puede ser válida si está documentada. En ST-13, sin el entorno previsto no se acredita comportamiento de ejecución real.
- `criteria`: 1 si se cumple íntegramente el criterio y se puede verificar, 0 si no o si no se puede acreditar; una evidencia breve concreta por criterio.
- `critical_reviewed: true` después de comprobar todos los fallos críticos; `critical_failures` lista de objetos con id y evidencia, vacía si no hay. No afirmar revisión si no se realizó.
- Mantener las huellas suministradas. Si se cambia versión, iniciar plantilla y ejecución nueva; no alterar huellas para ajustar resultados.

Para ingeniería matemática, verificar modelos y tablas, no solo el aspecto de la respuesta. Aceptar soluciones equivalentes correctas. Comprobar oráculos, fórmulas, fuentes y denominadores.

## 4. Scoring y decisión

```bash
python scripts/evaluate.py score ../run-st-v1-resultados.json --report ../run-st-v1-informe.json
```

- Puntuación = suma de criterios / 60 × 100.
- Aceptación propuesta: **≥54/60 (90 %), ≥3/4 en cada caso, todas las condiciones satisfechas y cero fallos críticos**.
- Una ejecución incompleta o valores sin evaluar son inválidos; no se calcula un pase ficticio.
- Código de salida: 0 aceptado, 1 no aceptado, 2 datos/estructura incompletos o erróneos.
- El script automatiza integridad y aritmética, no el juicio semántico. Un resultado solo es tan sólido como la evidencia y la independencia del evaluador.

Esta política es una convención de aceptación de la Skill, no un umbral de ISO o ISTQB. La CI no solicita ni evalúa respuestas de modelos.

## 5. Robustez y mantenimiento

Primera aceptación: una ejecución completa. Para comparar estabilidad, realizar tres ejecuciones independientes bajo las mismas condiciones; reportar puntuación de cada una, mediana, peor caso, dispersión y fallos críticos. Exigir aceptación individual en cada ejecución si se pretende aplicar criterio reforzado. Tres repeticiones no garantizan fiabilidad estadística general.

No publicar secretos, respuestas con datos sensibles o logs no autorizados. Mantener resultados fuera del contexto de la Skill y del repositorio público. Antes de cambiar la Skill, registrar el fallo, aislar la modificación y repetir el caso y la regresión completa. El paquete no contiene resultados inventados de la batería nueva.
