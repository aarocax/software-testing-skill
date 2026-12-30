"""Verify the Skill snapshot, metadata, offline links, documentation and eval contracts."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

from common import ROOT, SKILL, MANIFEST, load_suite, manifest_text, require

EXPECTED_REFERENCES = {
    "00_indice_fuentes.md", "01_catalogo_tecnicas_testing.md",
    "02_matriz_seleccion_tecnicas.md", "03_metricas_y_cobertura.md",
    "04_plantillas_testing.md", "05_ejemplos_validados.md", "06_ayuda_operativa.md",
}


def local_links(path: Path):
    """Check ordinary Markdown inline links outside fenced code blocks."""
    fence = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*(```+|~~~+)", line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker.startswith(fence):
                fence = None
            continue
        if fence:
            continue
        for match in re.finditer(r"\[[^\]\n]+\]\(([^)\s]+)\)", line):
            target = match.group(1).strip("<>")
            url = urlsplit(target)
            if url.scheme or url.netloc or not url.path:
                continue
            yield target, (path.parent / unquote(url.path)).resolve()


def verify_skill():
    content = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", content, re.S)
    require(match is not None, "Frontmatter YAML no válido.")
    front, body = yaml.safe_load(match.group(1)), match.group(2)
    require(isinstance(front, dict) and set(front) == {"name", "description"}, "Frontmatter: solo name y description.")
    require(front["name"] == SKILL.name == "software-testing", "Nombre inconsistente.")
    require(isinstance(front["description"], str) and 1 <= len(front["description"]) <= 1024, "Descripción inválida.")
    require(len(body.splitlines()) <= 500 and body.strip() != "", "SKILL.md vacío o superior a 500 líneas.")
    actual = {p.name for p in (SKILL / "references").glob("*.md")}
    require(actual == EXPECTED_REFERENCES, f"Referencias faltantes o no esperadas: {actual ^ EXPECTED_REFERENCES}")
    linked = {p.name for _, p in local_links(SKILL/"SKILL.md") if p.parent == SKILL/"references"}
    require(linked == EXPECTED_REFERENCES, "SKILL.md debe enlazar cada una de las siete referencias.")
    metadata = yaml.safe_load((SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8"))
    iface = metadata["interface"]
    require(25 <= len(iface["short_description"]) <= 64, "Descripción UI fuera de 25–64 caracteres.")
    require("$software-testing" in iface["default_prompt"], "La petición inicial debe mencionar la Skill.")
    for key in ("icon_small", "icon_large"):
        if key in iface:
            icon = (SKILL / iface[key]).resolve()
            require(icon.is_relative_to(SKILL) and icon.is_file(), f"Icono inválido: {key}")
    require(MANIFEST.read_text(encoding="utf-8") == manifest_text(), "La huella del contenido instalable no coincide. Revisar cambios, versión y auditoría; no regenerar automáticamente.")


def verify_docs():
    required = ["AGENTS.md", "README.md", "LICENSE.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
                "docs/INSTALACION.md", "docs/USO.md", "docs/PROCEDENCIA.md",
                "evals/README.md", "evals/cases.json", "evals/rubric.json",
                ".github/workflows/ci.yml", ".github/dependabot.yml"]
    for name in required:
        require((ROOT / name).is_file(), f"Falta {name}")
    paths = [ROOT / x for x in ("AGENTS.md", "README.md", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md", "LICENSE.md")]
    paths += list((ROOT / "docs").glob("*.md"))
    paths += list(SKILL.rglob("*.md"))
    paths += [ROOT / "evals" / "README.md"]
    for path in paths:
        for original, target in local_links(path):
            require(target.is_relative_to(ROOT) and target.exists(), f"Enlace interno roto en {path.relative_to(ROOT)}: {original}")
    # Prevent silent drift in the publicly documented resource counts.
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    require(f"v{version}" in readme, "README no refleja VERSION.")
    cases, _ = load_suite()
    require(f"{len(cases)} casos" in readme and f"{4*len(cases)} criterios" in readme, "Actualizar recuentos de evaluación en README.")
    # YAML parsing verifies structure, not the hosted runner behavior.
    for path in (ROOT / ".github").rglob("*.yml"):
        require(isinstance(yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.BaseLoader), dict), f"YAML no válido: {path.name}")
    wf = yaml.load((ROOT / ".github/workflows/ci.yml").read_text(), Loader=yaml.BaseLoader)
    require(wf["permissions"] == {"contents": "read"}, "CI debe limitar permisos por defecto.")
    for job in wf["jobs"].values():
        for step in job["steps"]:
            if "uses" in step:
                require(re.fullmatch(r"[^@]+@[0-9a-f]{40}", step["uses"]) is not None, "Acciones externas deben fijarse a SHA completa.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-manifest", action="store_true", help="Solo para mantenimiento deliberado, tras revisar la Skill/versionado.")
    args = parser.parse_args(argv)
    try:
        if args.refresh_manifest:
            MANIFEST.write_text(manifest_text(), encoding="utf-8", newline="\n")
        verify_skill()
        verify_docs()
        cases, rubric = load_suite()
        print(f"OK: estructura, metadatos, 7 referencias, huellas SHA-256, enlaces locales y {len(cases)} casos / {sum(map(len, rubric['criteria'].values()))} criterios.")
        print("No se han consultado enlaces externos ni ejecutado un modelo o GitHub Actions.")
        return 0
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
        print(f"VALIDACIÓN FALLIDA: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
