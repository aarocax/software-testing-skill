# Instrucciones de mantenimiento del repositorio

Este repositorio distribuye una Skill reutilizable. Para instalarla, utilizar solo skills/software-testing; no copiar herramientas de mantenimiento, evals o rúbricas.

- Preservar el alcance de SKILL.md, las siete referencias, sus IDs y el acceso a fuentes basado en evidencias. No modificar la instantánea instalada sin versionar y revisar el cambio.
- Para cambiar scripts o documentación, revisar CONTRIBUTING.md y ejecutar desde la raíz:
  - python scripts/validate_repo.py
  - python -m unittest discover -s tests -v
- No actualizar las huellas SHA-256 por conveniencia: hacerlo deliberadamente tras revisar versión y cambios de Skill.
- No realizar evaluaciones de comportamiento desde la raíz de este repositorio. Preparar sesiones aisladas con scripts/evaluate.py y mantener rúbrica, resultados y otros prompts fuera del contexto del agente evaluado.
- No publicar secretos, datos reales, resultados de evaluación internos ni textos de normas sin autorización. No publicar, etiquetar ni liberar cambios remotos sin solicitud expresa.
- La CI determinista no equivale a aprobación de comportamiento de un modelo; informar separadamente.
