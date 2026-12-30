# Contribuir y mantener

1. Trabajar en una rama de cambios. Definir qué requisito, comportamiento o fuente se modifica y por qué.
2. Mantener `SKILL.md` conciso; mover conocimiento detallado a references/ y actualizar sus enlaces. No añadir resultados de evaluación ni rúbricas a la carpeta instalable.
3. Identificar fuentes por edición, fecha, alcance autorizado y tipo de evidencia. No atribuir cláusulas no consultadas. Conservar IDs estables para referencias, técnicas, reglas, métricas y ejemplos.
4. Si cambia un oráculo/criterio, revisar casos y pruebas deterministas. No ajustar expectativas a una respuesta incorrecta.
5. Versionar deliberadamente el cambio: actualizar VERSION, README, CHANGELOG, el corte/versión que corresponda y las versiones de cases.json y rubric.json. Para una versión nueva de la Skill, actualizar también la versión de su ayuda.
6. Solo después de revisar los cambios del contenido instalable, actualizar su instantánea con `python scripts/validate_repo.py --refresh-manifest`. No usarlo para ocultar modificaciones inesperadas. Revisar el diff del manifiesto.
7. Ejecutar `python -m unittest discover -s tests -v` y `python scripts/validate_repo.py`; comprobar Actions.
8. Para cambios de comportamiento, ejecutar los casos afectados y la batería completa independiente. Guardar evidencias en ubicación privada; en el contexto de la Skill probada no introducir la rúbrica.
9. Revisar la licencia elegida y el permiso para distribuir nuevas referencias. No incluir datos reales, secretos, logs sensibles o material no autorizado.

Para decisiones de aceptación usar [evals/README.md](evals/README.md). Para publicar una versión seguir [docs/INSTALACION.md](docs/INSTALACION.md). El repositorio de distribución no sustituye el mecanismo de instalación de la Skill personal: mantener la correspondencia de versiones explícita.
