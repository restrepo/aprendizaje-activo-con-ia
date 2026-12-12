#!/usr/bin/env python3
"""Revisa la coherencia del registro de metodologías y de sus fichas.

Uso (desde la raíz del repositorio):
    python3 -B capacitacion/herramientas/verificar_registro.py [--aplicables]

Comprueba:
  - que cada entrada de registro.json tenga un estado válido y una ficha que exista;
  - que cada ficha tenga las secciones obligatorias de la plantilla;
  - que las fichas aprobadas o posteriores tengan responsable, fecha y alcance
    (las implementadas antes del registro se marcan con aprobada_por = "previa al registro");
  - que las implementadas digan qué se hizo en cada repositorio;
  - que no haya fichas en fichas/ fuera del registro.

Con --aplicables lista solo las fichas que se pueden implementar hoy.
Termina con código 1 si encuentra errores.
"""
import argparse
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
SECCIONES = [
    "Qué es",
    "Evidencia de la literatura",
    "Evidencia del curso",
    "Protocolo",
    "Implementación en `fundamentacion_en_fisica`",
    "Implementación en `calificador-examenes`",
    "Cómo saber si funcionó",
    "Errores frecuentes",
]
APLICABLES = {"aprobada", "en-implementacion", "implementada"}
FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--aplicables", action="store_true", help="listar solo las fichas que se pueden implementar")
    args = ap.parse_args()

    reg = json.loads((BASE / "registro.json").read_text(encoding="utf-8"))
    validos = set(reg["estados_validos"])
    errores, avisos = [], []
    vistos = set()

    for e in reg["fichas"]:
        fid = e["id"]
        if fid in vistos:
            errores.append(f"{fid}: id repetido")
        vistos.add(fid)
        if e["estado"] not in validos:
            errores.append(f"{fid}: estado «{e['estado']}» no válido")
        ruta = BASE / e["ficha"]
        if not ruta.exists():
            errores.append(f"{fid}: no existe {e['ficha']}")
            continue
        texto = ruta.read_text(encoding="utf-8")
        titulos = set(re.findall(r"^## (.+?)\s*$", texto, flags=re.M))
        for s in SECCIONES:
            if s not in titulos:
                errores.append(f"{fid}: falta la sección «{s}»")
        if not texto.startswith(f"# {fid} · "):
            errores.append(f"{fid}: el título debe empezar con «# {fid} · »")
        if e["estado"] in APLICABLES:
            previa = (e.get("aprobada_por") or "").lower() == "previa al registro"
            if not e.get("aprobada_por"):
                errores.append(f"{fid}: estado {e['estado']} sin aprobada_por")
            if not previa and not FECHA.match(e.get("fecha_aprobacion") or ""):
                errores.append(f"{fid}: estado {e['estado']} sin fecha_aprobacion AAAA-MM-DD")
            if not e.get("alcance"):
                errores.append(f"{fid}: estado {e['estado']} sin alcance")
        if e["estado"] == "implementada":
            imp = e.get("implementacion") or {}
            for repo in ("lecciones", "examenes"):
                if not imp.get(repo):
                    errores.append(f"{fid}: implementada sin implementacion.{repo} (commit, enlace o «no aplica»)")
        if e["estado"] == "descartada" and not e.get("notas"):
            avisos.append(f"{fid}: descartada sin motivo en notas")

    for f in sorted((BASE / "fichas").glob("[GE][0-9][0-9]-*.md")):
        if f.name[:3] not in vistos:
            errores.append(f"{f.name}: ficha que no está en registro.json")

    if args.aplicables:
        for e in reg["fichas"]:
            if e["estado"] in APLICABLES:
                print(f"{e['id']}\t{e['estado']}\t{e.get('alcance')}\t{e['titulo']}")
    else:
        cuenta = {}
        for e in reg["fichas"]:
            cuenta[e["estado"]] = cuenta.get(e["estado"], 0) + 1
        print(f"{len(reg['fichas'])} fichas: " + ", ".join(f"{v} {k}" for k, v in sorted(cuenta.items())))
    for a in avisos:
        print("aviso:", a)
    for m in errores:
        print("error:", m)
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
