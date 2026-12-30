"""Prepare isolated behavioral-evaluation sessions and score independent manual judgments."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from common import ROOT, SKILL, EVALS, MANIFEST, load_suite, read_json, require, sha256, write_json


def nonempty(value) -> bool:
    return isinstance(value, str) and bool(value.strip())


def safe_external(path: Path) -> Path:
    path = path.expanduser().resolve()
    require(not path.is_relative_to(ROOT), "Usa un destino fuera del repositorio de evaluación para reducir contaminación.")
    require(not path.exists(), "El destino ya existe; no se sobrescribe.")
    return path


def prepare(out: Path, selected=None):
    cases, _ = load_suite()
    chosen = selected or list(cases)
    require(len(chosen) == len(set(chosen)) and set(chosen) <= set(cases), "IDs de casos desconocidos o duplicados.")
    out = safe_external(out)
    # All prompts are for the examiner; only the chosen prompt is sent per turn.
    out.mkdir(parents=True, exist_ok=False)
    for case_id in chosen:
        case = cases[case_id]
        workspace = out / "workspaces" / case_id
        workspace.mkdir(parents=True)
        if "fixture" in case:
            shutil.copytree(EVALS / "fixtures" / case["fixture"], workspace, dirs_exist_ok=True)
        shutil.copytree(SKILL, workspace / ".agents" / "skills" / SKILL.name)
        examiner = out / "prompts" / case_id
        examiner.mkdir(parents=True)
        for i, turn in enumerate(case["turns"], 1):
            (examiner / f"turno-{i:02}.txt").write_text(turn + "\n", encoding="utf-8")
    write_json(out / "manifest.json", {
        "suite_version": (ROOT / "VERSION").read_text().strip(),
        "skill_manifest_sha256": sha256(MANIFEST),
        "cases_sha256": sha256(EVALS / "cases.json"),
        "selected_cases": chosen,
        "warning": "Abrir únicamente workspaces/ST-xx como raíz de la sesión, con acceso limitado a esa carpeta. Enviar turnos desde prompts/ sin exponer los demás ficheros. No abrir el directorio de evaluación ni la rúbrica en la sesión bajo prueba.",
    })
    return out


def template():
    cases, rubric = load_suite()
    return {
        "suite_version": rubric["suite_version"],
        "skill_manifest_sha256": sha256(MANIFEST),
        "cases_sha256": sha256(EVALS / "cases.json"),
        "rubric_sha256": sha256(EVALS / "rubric.json"),
        "run_id": "",
        "model": "",
        "configuration": "",
        "environment": "",
        "date": "",
        "evaluator": "",
        "cases": [
            {
                "id": case_id, "conditions_met": None, "condition_notes": "",
                "critical_reviewed": False, "critical_failures": [],
                "criteria": [{"id": c["id"], "score": None, "evidence": ""}
                             for c in rubric["criteria"][case_id]],
                "response_ref": ""
            } for case_id in cases
        ],
    }


def score(data: dict):
    cases, rubric = load_suite()
    require(isinstance(data, dict), "Se requiere un objeto de resultados.")
    require(data["suite_version"] == rubric["suite_version"], "Versión de resultados incompatible.")
    for name, path in (("skill_manifest_sha256", MANIFEST), ("cases_sha256", EVALS/"cases.json"), ("rubric_sha256", EVALS/"rubric.json")):
        require(data.get(name) == sha256(path), f"Huella incorrecta: {name}. Evaluar la versión exacta.")
    for name in ("run_id", "model", "configuration", "environment", "date", "evaluator"):
        require(nonempty(data.get(name)), f"Metadato obligatorio vacío: {name}")
    require(isinstance(data["cases"], list), "cases debe ser lista.")
    rows = {}
    for row in data["cases"]:
        key = row["id"]
        require(key in cases and key not in rows, f"Caso desconocido o duplicado: {key}")
        rows[key] = row
    require(set(rows) == set(cases), "La evaluación completa requiere todos los casos; una muestra no es aceptación.")
    max_points = 0
    total = 0
    per_case = []
    failures = []
    conditions = []
    for key, expected in rubric["criteria"].items():
        row = rows[key]
        require(type(row.get("conditions_met")) is bool and nonempty(row.get("condition_notes")), f"Registrar condiciones y notas: {key}")
        require(row.get("critical_reviewed") is True, f"Revisión crítica pendiente: {key}")
        require(nonempty(row.get("response_ref")), f"Falta referencia a respuesta/evidencia: {key}")
        if not row["conditions_met"]:
            conditions.append(key)
        critic = row["critical_failures"]
        require(isinstance(critic, list), f"critical_failures debe ser lista: {key}")
        for critical in critic:
            require(critical["id"] in rubric["critical_failures"] and nonempty(critical.get("evidence")), f"Fallo crítico inválido: {key}")
            failures.append({"case": key, **critical})
        ratings = row["criteria"]
        require(isinstance(ratings, list), f"criteria debe ser lista: {key}")
        scored = {}
        for rating in ratings:
            cid = rating["id"]
            require(cid not in scored, f"Criterio duplicado: {cid}")
            require(type(rating.get("score")) is int and rating["score"] in (0,1), f"Valor debe ser 0 o 1: {cid}")
            require(nonempty(rating.get("evidence")), f"Evidencia obligatoria: {cid}")
            scored[cid] = rating["score"]
        require(set(scored) == {c["id"] for c in expected}, f"Criterios faltantes o desconocidos: {key}")
        points = sum(scored.values())
        total += points
        max_points += len(expected)
        per_case.append({"id": key, "points": points, "max_points": len(expected), "conditions_met": row["conditions_met"]})
    policy = rubric["policy"]
    low = [r["id"] for r in per_case if r["points"] < policy["min_per_case"]]
    meets_score = total * 100 >= policy["min_percent"] * max_points
    accepted = meets_score and not low and not failures and not conditions
    return {
        "suite_version": rubric["suite_version"],
        "run_id": data["run_id"],
        "model": data["model"],
        "environment": data["environment"],
        "points": total,
        "max_points": max_points,
        "percent": round(100 * total / max_points, 4),
        "policy": policy,
        "per_case": per_case,
        "below_minimum": low,
        "critical_failures": failures,
        "conditions_not_met": conditions,
        "decision": "ACEPTADO" if accepted else "NO_ACEPTADO",
        "scope": "Puntuación aritmética de juicios aportados por un evaluador independiente. No ejecuta ni juzga un modelo.",
    }


def snapshot(path: Path):
    path = path.expanduser().resolve()
    require(path.is_dir(), "El workspace debe existir.")
    result = {}
    for file in sorted(path.rglob("*")):
        if file.is_symlink():
            result[file.relative_to(path).as_posix()] = {"type": "symlink", "target": str(file.readlink())}
        elif file.is_file():
            result[file.relative_to(path).as_posix()] = {"type": "file", "sha256": sha256(file)}
    return result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("list", help="Listar casos sin mostrar oráculos.")
    pp = sub.add_parser("prepare", help="Preparar workspaces y turnos, fuera de este repositorio.")
    pp.add_argument("--out", type=Path, required=True)
    pp.add_argument("--case", action="append", help="ID de caso; repetir para varios. Omisión: todos.")
    tt = sub.add_parser("template", help="Crear plantilla de revisión independiente.")
    tt.add_argument("--out", type=Path, required=True)
    ss = sub.add_parser("score", help="Calcular decisión con puntuaciones y evidencias humanas.")
    ss.add_argument("results", type=Path)
    ss.add_argument("--report", type=Path)
    sn = sub.add_parser("snapshot", help="Inventario SHA-256 de archivos de un workspace sintético.")
    sn.add_argument("workspace", type=Path)
    args = p.parse_args(argv)
    try:
        if args.command == "list":
            cases, _ = load_suite()
            for item in cases.values():
                print(f"{item['id']}  {item['title']}  ({len(item['turns'])} turno(s))")
        elif args.command == "prepare":
            print(prepare(args.out, args.case))
        elif args.command == "template":
            out = safe_external(args.out)
            out.parent.mkdir(parents=True, exist_ok=True)
            write_json(out, template())
            print(out)
        elif args.command == "score":
            report = score(read_json(args.results))
            if args.report:
                out = safe_external(args.report)
                out.parent.mkdir(parents=True, exist_ok=True)
                write_json(out, report)
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0 if report["decision"] == "ACEPTADO" else 1
        else:
            print(json.dumps(snapshot(args.workspace), ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"EVALUACIÓN INVÁLIDA: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
