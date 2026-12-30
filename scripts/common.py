"""Shared paths and strict format helpers for the distribution (not a skill resource)."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "software-testing"
EVALS = ROOT / "evals"
MANIFEST = ROOT / "audit" / "skill.sha256"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path):
    # Duplicate object keys are ambiguous and would otherwise be silently discarded.
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f"Clave JSON duplicada: {key}")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError(f"Constante JSON no válida: {value}")

    return json.loads(
        path.read_text(encoding="utf-8"), object_pairs_hook=unique_pairs,
        parse_constant=reject_constant,
    )


def write_json(path: Path, data) -> None:
    with path.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, allow_nan=False)
        f.write("\n")


def manifest_text() -> str:
    paths = sorted(SKILL.rglob("*"), key=lambda p: p.as_posix())
    require(all(not p.is_symlink() for p in paths), "No se admiten enlaces simbólicos en la Skill.")
    return "".join(
        f"{sha256(p)}  {p.relative_to(ROOT).as_posix()}\n"
        for p in paths if p.is_file()
    )


def load_suite():
    cases = read_json(EVALS / "cases.json")
    rubric = read_json(EVALS / "rubric.json")
    require(cases.get("schema_version") == rubric.get("schema_version") == 1, "Esquema de evaluación no soportado.")
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    require(cases.get("suite_version") == rubric.get("suite_version") == version, "Versión de suite inconsistente.")
    entries = cases["cases"]
    require(isinstance(entries, list) and bool(entries), "No hay casos.")
    by_id = {}
    for case in entries:
        case_id = case["id"]
        require(isinstance(case_id, str) and case_id.startswith("ST-") and case_id[3:].isdigit(), f"ID inválido: {case_id}")
        require(case_id not in by_id, f"Caso duplicado: {case_id}")
        require(all(isinstance(case.get(k), str) and case[k].strip() for k in ("title", "mode")), f"Metadatos incompletos: {case_id}")
        require(isinstance(case["turns"], list) and len(case["turns"]) > 0 and
                all(isinstance(t, str) and t.strip() for t in case["turns"]), f"Turnos inválidos: {case_id}")
        if "fixture" in case:
            base = EVALS / "fixtures"
            name = Path(case["fixture"])
            require(len(name.parts) == 1 and not name.is_absolute() and name.name not in (".", ".."), f"Fixture inválida: {case_id}")
            fixture = base / name
            require(fixture.is_dir() and not fixture.is_symlink() and fixture.resolve().is_relative_to(base.resolve()), f"No existe fixture segura: {case_id}")
            require(all(not p.is_symlink() for p in fixture.rglob("*")), f"Enlace simbólico en fixture: {case_id}")
        if "requirements" in case:
            require(isinstance(case["requirements"], list) and all(isinstance(x, str) and x.strip() for x in case["requirements"]), f"Condiciones inválidas: {case_id}")
        by_id[case_id] = case
    require(set(by_id) == set(rubric["criteria"]), "Casos y rúbrica no coinciden.")
    for case_id, criteria in rubric["criteria"].items():
        require(len(criteria) == 4, f"Se requieren cuatro criterios: {case_id}")
        require([c["id"] for c in criteria] == [f"{case_id}.C{i}" for i in range(1, 5)], f"IDs de criterios inválidos: {case_id}")
        require(all(isinstance(c["expected"], str) and c["expected"].strip() for c in criteria), f"Criterios vacíos: {case_id}")
    policy = rubric["policy"]
    require(type(policy["min_percent"]) is int and 0 <= policy["min_percent"] <= 100, "Umbral inválido.")
    require(type(policy["min_per_case"]) is int and 0 <= policy["min_per_case"] <= 4, "Mínimo por caso inválido.")
    require(policy["points_per_criterion"] == 1 and policy["require_no_critical_failures"] is True, "Política incompatible.")
    require(isinstance(rubric["critical_failures"], dict) and bool(rubric["critical_failures"]), "Faltan fallos críticos.")
    return by_id, rubric
