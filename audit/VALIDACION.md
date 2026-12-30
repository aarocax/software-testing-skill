# Informe de validación local — distribución v1.0.0

**Fecha de revisión:** 2026-12-30. **Objeto:** paquete de distribución para GitHub, no examen completo de un modelo.

| Comprobación | Resultado observado |
|---|---|
| Comparación contra Skill instalada | 10 archivos instalables idénticos por bytes, incluidos metadatos e icono. |
| Huella SHA-256 | Coincide con audit/skill.sha256 para todos los archivos instalables. |
| Estructura | Frontmatter, metadatos, siete archivos de referencia, rutas locales y YAML de CI válidos según los verificadores del paquete. |
| Batería de comportamiento | 15 casos, 60 criterios y 6 clasificaciones de fallo crítico coherentes; ejecución semántica completa pendiente. |
| Python 3.12.16 + PyYAML 6.0.3 | Validador correcto; 23 pruebas deterministas ejecutadas, 23 correctas (dependencia fijada). |
| Python 3.13.5 + PyYAML 6.0.2 | Validador correcto; 23 pruebas deterministas ejecutadas, 23 correctas (comprobación adicional con la versión instalada de PyYAML, distinta de la fijada). |
| Python 3.11 | No disponible localmente; previsto en la matriz de GitHub Actions. |
| CLI de evaluación | Ayuda, preparación aislada, scoring, plantilla incompleta, rechazo por mínimo, fallo crítico, condición de entorno, duplicados y códigos de salida comprobados. |
| Actualidad del README | Versión, numeración, mapa y enlaces internos, sintaxis de instalación, distinción CI/evaluación semántica, licencia pendiente y limitaciones revisados. |
| GitHub Actions | YAML analizado, permisos de lectura, SHAs de acciones verificados contra publicaciones oficiales; workflow hospedado aún no ejecutado. |

Comandos locales:

```bash
python scripts/validate_repo.py
python -m unittest discover -s tests -v
python scripts/evaluate.py --help
python3.13 scripts/validate_repo.py
python3.13 -m unittest discover -s tests -v
```

Salida resumida de las dos ejecuciones de unittest:

```text
Ran 23 tests
OK
```

Las pruebas de scoring emplean calificaciones deliberadamente sintéticas para probar aritmética y rechazo; no son calificaciones procedentes de un modelo. Los tests de fixtures comprueban defectos introducidos intencionadamente en sistemas de ejemplo; no acreditan ningún producto real.

Las fuentes de DOC-00 conservan su corte de 2026-12-27; no se ha repetido una auditoría de textos normativos. No se ha creado ni publicado el repositorio en GitHub. La primera ejecución real de la CI y la aceptación del comportamiento mediante todos los casos quedan pendientes de la utilización en el entorno objetivo.
