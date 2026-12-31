# Software Testing Skill

**Versión de distribución: v1.0.0 (Skill v1.0)** · **Base: Prompt maestro V9** · **Corte documental de las referencias: 2026-12-27**  
**Revisión de la documentación del repositorio: 2026-12-30**

Skill reutilizable de ingeniería de testing de software y QA avanzadas para Codex y ChatGPT cuando la Skill esté disponible. Combina una metodología común, documentación técnica consultable a demanda y trabajo operativo sobre repositorios autorizados. Es agnóstica respecto a lenguajes, frameworks, plataformas y proveedores.

No necesita un framework de testing propio ni acceso a un servicio de IA para validar la estructura del paquete. La ejecución de pruebas de un producto depende de su entorno, herramientas y permisos.

## Inicio rápido

1. Crea un repositorio de GitHub (recomendado: privado inicialmente) y sube **el contenido de este directorio**. No subas el ZIP sin extraerlo.
2. En un Codex que disponga de `$skill-installer`, invoca en el chat:

   ```text
   $skill-installer install https://github.com/TU_USUARIO/software-testing-skill/tree/main/skills/software-testing
   ```

   Sustituye `TU_USUARIO` y el nombre del repositorio/rama si son distintos. Para repositorios privados, el cliente necesita acceso autorizado. Alternativa: instalar la carpeta `skills/software-testing` [manualmente](docs/INSTALACION.md).
3. Selecciona la Skill y comprueba su ayuda:

   ```text
   $software-testing ayuda
   ```

En ChatGPT, cuando esté disponible en el selector de Skills, escribe `@` y selecciona Software Testing, o pide explícitamente que se utilice. Una copia en GitHub no instala por sí sola la Skill en todos los clientes de ChatGPT. Para el proceso de integración y distribución, véase [Instalación](docs/INSTALACION.md).

## Capacidades

| Modo | Qué hace |
|---|---|
| Formación | Explica/compara técnicas, cobertura, oráculos y límites. |
| Análisis y auditoría | Contrasta requisitos, arquitectura, código y pruebas; detecta carencias y riesgos, sin editar por defecto. |
| Diseño y estrategia | Selecciona técnicas por objetivos, riesgos y coste; genera casos, planes, criterios y trazabilidad. |
| Implementación | Adapta pruebas al lenguaje/framework y reglas del repositorio, dentro del alcance autorizado. |
| Ejecución y diagnóstico | Ejecuta solo pruebas viables y autorizadas, registra comandos, resultados, bloqueos y defectos. |
| Calidad específica | Rendimiento, seguridad autorizada, accesibilidad, datos, resiliencia, ML, IA generativa y agentes. |
| Métricas y mejora | Calcula e interpreta cobertura/eficacia/progreso; prioriza mejoras y riesgos residuales. |

La Skill distingue diseño, ejercicio, verificación y ejecución real; no promete cobertura ni calidad que no se hayan medido. No sustituye normativa aplicable, revisiones humanas ni autorización de pruebas disruptivas.

## Paquete instalable

```text
skills/software-testing/
├── SKILL.md
├── agents/openai.yaml
├── assets/icon.svg
└── references/
    ├── 00_indice_fuentes.md
    ├── 01_catalogo_tecnicas_testing.md
    ├── 02_matriz_seleccion_tecnicas.md
    ├── 03_metricas_y_cobertura.md
    ├── 04_plantillas_testing.md
    ├── 05_ejemplos_validados.md
    └── 06_ayuda_operativa.md
```

| Documento | Alcance |
|---|---|
| [SKILL.md](skills/software-testing/SKILL.md) | Instrucciones operativas, modos, enrutamiento y evidencias. |
| [DOC-00](skills/software-testing/references/00_indice_fuentes.md) | 30 referencias verificadas en la fecha de corte; naturaleza y límites. |
| [DOC-01](skills/software-testing/references/01_catalogo_tecnicas_testing.md) | 32 técnicas/enfoques y ámbitos de testing. |
| [DOC-02](skills/software-testing/references/02_matriz_seleccion_tecnicas.md) | 15 reglas de selección y combinación de técnicas. |
| [DOC-03](skills/software-testing/references/03_metricas_y_cobertura.md) | 37 métricas e indicadores con definiciones, fórmulas y límites. |
| [DOC-04](skills/software-testing/references/04_plantillas_testing.md) | 15 plantillas adaptables de testing. |
| [DOC-05](skills/software-testing/references/05_ejemplos_validados.md) | 15 ejemplos sintéticos resueltos; no son ejecuciones de sistemas reales. |
| [Ayuda](skills/software-testing/references/06_ayuda_operativa.md) | Guía operativa, prompts, troubleshooting y mantenimiento. |

El contenido instalable se conserva **byte a byte** respecto de la Skill personal v1.0 exportada. El icono y los metadatos de interfaz forman parte de esa instantánea. El archivo [audit/skill.sha256](audit/skill.sha256) permite detectar cambios no registrados.

## Ejemplos de peticiones

- `$software-testing Explica las diferencias entre cobertura de decisiones, condiciones y MC/DC con un ejemplo.`
- `$software-testing Deriva EP, BVA y tabla de decisión de estos requisitos; calcula cobertura de diseño. No ejecutes pruebas.`
- `$software-testing Audita las pruebas existentes, solo lectura y sin ejecutar; identifica riesgos y propone mejoras.`
- `$software-testing Implementa los casos aprobados con el framework existente. No toques código productivo; ejecuta las pruebas focalizadas si el entorno lo permite.`
- `$software-testing Ejecuta el conjunto de regresión pertinente e informa comandos, errores, cobertura realmente medida y riesgo residual.`

Más ejemplos y reglas de trabajo en [Uso](docs/USO.md).

## Validación local y CI

Requisitos de **mantenimiento de este repositorio**, no de la Skill: Python 3.11–3.13, pip y PyYAML fijado en [requirements-dev.txt](requirements-dev.txt).

Desde la raíz, preferiblemente en un entorno virtual Python activado:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repo.py
python -m unittest discover -s tests -v
```

La validación comprueba frontmatter, nombre y tamaño, metadatos, siete referencias, enlaces internos, archivos esperados, huellas SHA-256, consistencia de casos/rúbrica y configuración básica de CI. Las pruebas deterministas contrastan oráculos calculables, casos sintéticos y lógica de puntuación/rechazo.

[GitHub Actions](.github/workflows/ci.yml) ejecuta estas comprobaciones en push a main/master, tags v*, pull request y ejecución manual, en Python 3.11, 3.12 y 3.13. Usa permisos de lectura, credenciales no persistentes y acciones fijadas por SHA. No requiere claves de API, no llama a modelos ni publica releases automáticamente. La primera ejecución real se producirá cuando se suba y habilite el repositorio. [Dependabot](.github/dependabot.yml) propone actualizaciones mensuales de acciones y dependencias.

The pull request's Checks tab shows the result and logs for each run.

## Evaluaciones de comportamiento

La batería v1.0.0 incluye **15 casos y 60 criterios**, basados en la evaluación de V9 y ampliados para repositorios, pairwise, ejecución, diagnóstico y ayuda. Los materiales de evaluación no se instalan con la Skill.

```bash
python scripts/evaluate.py list
python scripts/evaluate.py prepare --out ../software-testing-eval-run
python scripts/evaluate.py template --out ../software-testing-results.json
# Después de la evaluación independiente, completar la plantilla con evidencias.
python scripts/evaluate.py score ../software-testing-results.json
```

La preparación crea workspaces separados y turnos para el examinador; abrir exclusivamente la carpeta del caso. La puntuación valida datos aportados por un evaluador independiente, exige ≥54/60, ≥3/4 por caso, condiciones requeridas satisfechas y cero fallos críticos. No es una evaluación automática de respuestas del modelo. Los casos con entorno insuficiente no pueden conducir a una aceptación completa.

Consulta el [protocolo de evaluación](evals/README.md), las [entradas](evals/cases.json) y la [rúbrica](evals/rubric.json). Los 10 casos y la rúbrica originales de V9 también se preservan como referencia histórica en [evals/legacy/](evals/legacy/).

## Estructura del repositorio de distribución

- `skills/`: carpeta instalable; separar de las herramientas de mantenimiento.
- `docs/`: instalación, uso, procedencia, publicación y documentación de V9.
- `evals/`: casos, rúbrica, protocolo, fixtures sintéticas y evaluación histórica de V9.
- `scripts/`, `tests/`: validación, preparación, puntuación y pruebas deterministas.
- `.github/`: workflow de CI y Dependabot.
- `audit/`: huellas del contenido instalable e informe de verificación local.
- `AGENTS.md`, `VERSION`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `LICENSE.md`: control y mantenimiento.

## Estado y mantenimiento

La Skill v1.0 fue probada previamente con dos escenarios sintéticos independientes (diseño pairwise y auditoría estática). Este paquete añade una batería más amplia y ha superado localmente **23 pruebas deterministas de 23** en Python 3.12 (con la dependencia fijada) y en Python 3.13 (con la dependencia instalada en ese entorno). **No se declara superada una ejecución de los 15 casos por un modelo**. Ver [validación local](audit/VALIDACION.md) y [procedencia](docs/PROCEDENCIA.md).

No se afirma que las normas o fuentes estén vigentes después del corte documental. Comprobar edición, texto autorizado, ámbito y aplicabilidad cuando corresponda. Los documentos propios no son reproducciones de normas.

Antes de publicar en abierto, definir la licencia deliberadamente; [LICENSE.md](LICENSE.md) deja constancia de que la decisión está pendiente. No incluir datos sensibles, resultados internos ni copias no autorizadas de normas.

- [Publicación en GitHub](docs/INSTALACION.md)
- [Uso y FAQ](docs/USO.md)
- [Contribuir](CONTRIBUTING.md)
- [Cambios](CHANGELOG.md)
- [Seguridad](SECURITY.md)

Documentación oficial: [Build skills](https://learn.chatgpt.com/docs/build-skills), [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [repositorio Skill Installer](https://github.com/openai/skills), [importar código a GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github), [GitHub Actions](https://docs.github.com/en/actions).
