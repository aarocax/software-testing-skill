# Manual de usuario de software-testing

## Invocación y propósito

La Skill proporciona el método; el mensaje del usuario fija el objetivo, el alcance y las autorizaciones. En Codex, invócala como `$software-testing` cuando esté disponible; en ChatGPT, selecciona mediante `@` o pide utilizar software-testing. La ayuda incluida se describe en [06_ayuda_operativa.md](../skills/software-testing/references/06_ayuda_operativa.md). Para un concepto no se necesita repositorio.

## Qué información aportar

- Objetivo observable (aprender, diseñar, analizar, implementar, ejecutar, decidir).
- Objeto y versión, requisitos, reglas de negocio, arquitectura e interfaces según relevancia.
- Alcance, riesgos, recursos, restricciones de entorno y autorización.
- Evidencia disponible y entregable esperado.
- Límites explícitos de edición, ejecución, acceso y presupuesto.

Ejemplo:

```text
$software-testing Analiza el requisito adjunto. Selecciona técnicas según riesgo,
deriva condiciones, datos y oráculos. Calcula cobertura de diseño, documenta
supuestos y huecos. No implementes ni ejecutes pruebas.
```

## De análisis a mejora

| Fase | Petición | Resultado esperado |
|---|---|---|
| Análisis | Audita el componente; solo lectura, no ejecutar. | Riesgos, ambigüedades, hallazgos con evidencias. |
| Diseño | Selecciona técnicas y diseña casos. | Obligaciones, oráculos, cobertura de diseño y huecos. |
| Implementación | Añade casos aprobados sin editar producto. | Archivos de prueba, cambios focalizados. |
| Verificación | Ejecuta los comandos pertinentes en el entorno autorizado. | Recuentos, fallos, resultados y cobertura realmente medida. |
| Decisión/mejora | Evalúa riesgos residuales y recomienda acciones. | Criterios de salida y priorización, no aprobación automática. |

En repositorios, utilizar AGENTS.md para instrucciones específicas: framework, estructura, comandos reales, límites de edición, entorno y criterios de aceptación. No duplicar allí las referencias de esta Skill. Para un trabajo estrictamente de lectura, decir explícitamente «no ejecutar ni modificar».

## Ejemplos por modo

- Formación: explica propiedades metamórficas y oráculos para un clasificador.
- Diseño: genera tabla de decisión y reglas factibles de una política de descuentos.
- Cobertura: enumera interacciones t-way factibles y distingue ejecución de diseño.
- Implementación: añade pruebas unittest conforme al requisito y la versión del código.
- Auditoría: identifica tests sin aserciones sustantivas, acoplamiento a implementación y flakiness.
- Seguridad: diseña una evaluación defensiva exclusivamente para un laboratorio autorizado, sin ejecutarla.
- IA: diseña un dataset, segmentos, rúbricas, relaciones metamórficas y control de acciones para un agente simulado.

## Preguntas frecuentes

**¿Debo repetir V9 o cargar sus seis documentos?** No, si la Skill está disponible y se ha seleccionado. Adjunta únicamente el contexto específico del sistema y la evidencia que no tenga disponible.

**¿Usa siempre todos los documentos?** No. SKILL.md indica rutas de consulta según lo que se esté haciendo. Así se evita carga innecesaria.

**¿Puede comprobar una norma de pago?** Solo si dispone de acceso autorizado al texto pertinente. Una ficha o referencia bibliográfica no permite afirmar una cláusula específica.

**¿Una cobertura de ramas alta garantiza calidad?** No; requiere oráculos, evidencia de comportamiento, diversidad de riesgos y cobertura adecuada.

**¿Puede ejecutar tests en mi sistema?** Solo si ese entorno está disponible y tiene permisos, dependencias y controles. Si falla la infraestructura debe declarar bloqueo e información que falta, no inventar resultados.

**¿Cómo actualizo la Skill?** Revisa versiones y cambios de referencia, integra la nueva versión según la [instalación](INSTALACION.md) y ejecuta las comprobaciones y regresiones. No se presume actualización de instalaciones remotas.

**¿Cómo sé si se comporta como espero?** Aplica la [batería de evaluación independiente](../evals/README.md). La validación estructural y el scoring no sustituyen esa prueba.
