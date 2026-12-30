# Procedencia, versión y límites de la distribución

- Skill nominal: software-testing v1.0. Distribución GitHub: v1.0.0.
- Fecha de preparación/revisión: 2026-12-30. Fecha de corte original de los documentos metodológicos: 2026-12-27.
- La carpeta instalable se ha exportado de la Skill personal existente, sin cambios de contenido. Se conserva el fichero de metadatos y el icono que tenía la instalación. La [instantánea SHA-256](../audit/skill.sha256) cubre los diez archivos instalables.
- Se preserva el [Prompt maestro V9](prompt-maestro-v9.md) como antecedente de diseño, no como una segunda instrucción cargada por la Skill.
- Se preservan las consultas y la rúbrica iniciales de V9 en [evals/legacy](../evals/legacy/), fuera del contexto bajo prueba.
- La batería actual adapta esas entradas y añade escenarios de trabajo con repositorios, diagnóstico, pairwise restringido y ayuda. La variante de BVA de ST-02 explicita el criterio de tres valores en ambas particiones limítrofes para evitar mezclar denominadores. Las reglas de aceptación se declaran como convenciones de evaluación, no exigencias normativas.
- Las validaciones por dos pruebas independientes previas (pairwise y auditoría de solo lectura) fueron ilustrativas; esta distribución no incluye transcripciones no disponibles ni las convierte en un informe de aceptación exhaustiva. La nueva batería no se declara evaluada de forma completa.
- Las treinta referencias metodológicas se identificaron en la fecha de corte. El material es una síntesis propia; no se incluyen los textos de normas sujetos a licencia. Revisar versiones, vigencia y acceso autorizado antes de afirmar conformidad.
- Las acciones de CI se fijan a commits verificados en los listados oficiales de publicación de [checkout v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) y [setup-python v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0). La configuración se verifica localmente; no se ha ejecutado en GitHub.

Consultar [informe de validación local](../audit/VALIDACION.md).
