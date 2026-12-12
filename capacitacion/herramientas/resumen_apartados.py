#!/usr/bin/env python3
"""Resumen anónimo, apartado por apartado, de una tanda de exámenes calificados.

Lee el examen.json del calificador (rúbrica con las partes y su puntaje máximo)
y las notas de calificación en el formato de la sección 7 de la skill
calificador-parcial: un archivo notas_eN.txt por estudiante, o un solo archivo
con secciones «===== notas_eN.txt =====». En cada nota, las líneas de puntaje
tienen la forma

    <id-de-la-parte> <puntos> <lo que escribió> | <justificación>

Escribe, para cada parte: puntos posibles, logro del grupo (%), número de ceros
y número de estudiantes con puntaje completo; luego el logro por problema, la
nota media y, si las notas terminan el comentario con el tipo de error entre
corchetes («… | comentario [unidades]», ficha G06), cuántas veces aparece cada tipo. **No escribe nombres, identificaciones ni correos**: solo agregados.

Uso:
    python3 -B resumen_apartados.py examen.json CARPETA_O_ARCHIVO [--markdown] [--escala 5]

Las notas son datos de estudiantes: guárdelas fuera de cualquier repositorio.
"""
import argparse
import json
import re
import sys
from pathlib import Path

LINEA = re.compile(r"^\s*(\d+-[A-Za-z0-9]+)\s+(\d+(?:[.,]\d+)?)\s")
TIPO = re.compile(r"\[([^\[\]]+)\]\s*$")


def leer_notas(ruta: Path) -> list[str]:
    """Devuelve el texto de cada estudiante."""
    if ruta.is_dir():
        return [p.read_text(encoding="utf-8") for p in sorted(ruta.glob("notas_e*.txt"))]
    texto = ruta.read_text(encoding="utf-8").replace("\\_", "_").replace("\\=", "=")
    partes = re.split(r"^=+\s*notas_e\d+\.txt\s*=+\s*$", texto, flags=re.M)
    return [p for p in partes[1:] if p.strip()]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("examen_json")
    ap.add_argument("notas", help="carpeta con notas_eN.txt o archivo único con secciones")
    ap.add_argument("--markdown", action="store_true", help="salida como tablas Markdown")
    ap.add_argument("--escala", type=float, default=None, help="nota máxima (por defecto, escala_max del JSON o 5)")
    args = ap.parse_args()

    examen = json.loads(Path(args.examen_json).read_text(encoding="utf-8"))
    partes = [(p["n"], q["id"], q["max"], q["txt"]) for p in examen["problemas"] for q in p["partes"]]
    maximos = {pid: mx for _, pid, mx, _ in partes}
    total_max = sum(maximos.values())
    escala = args.escala or examen.get("escala_max", 5)

    estudiantes = []
    tipos = {}
    for texto in leer_notas(Path(args.notas)):
        puntos = {}
        for linea in texto.splitlines():
            m = LINEA.match(linea.replace("\\-", "-"))
            if m and m.group(1) in maximos:
                puntos[m.group(1)] = float(m.group(2).replace(",", "."))
                t = TIPO.search(linea.replace("\\[", "[").replace("\\]", "]"))
                if t:
                    tipos[t.group(1).strip()] = tipos.get(t.group(1).strip(), 0) + 1
        if puntos:
            estudiantes.append(puntos)
    n = len(estudiantes)
    if n == 0:
        print("No se encontraron notas con el formato esperado.", file=sys.stderr)
        return 1

    filas = []
    for prob, pid, mx, txt in partes:
        v = [e.get(pid, 0.0) for e in estudiantes]
        filas.append((prob, pid, mx, 100 * sum(v) / (n * mx), sum(1 for x in v if x == 0), sum(1 for x in v if x >= mx), txt))
    totales = [sum(e.values()) for e in estudiantes]
    notas = [escala * t / total_max for t in totales]
    aprobados = sum(1 for x in notas if x >= 0.6 * escala - 1e-9)

    def pct(x):
        return f"{x:.0f} %"

    if args.markdown:
        coma = lambda x, d=1: f"{x:.{d}f}".replace(".", ",")
        print(f"Exámenes: {n}. Nota media: {coma(sum(notas)/n)} de {escala:g}. "
              f"Con {coma(0.6*escala)} o más: {aprobados} de {n}.\n")
        print("| Apartado | Puntos | Logro | Ceros | Completos | Criterio |")
        print("|---|---|---|---|---|---|")
        for prob, pid, mx, lg, ceros, comp, txt in filas:
            print(f"| {pid} | {mx} | {pct(lg)} | {ceros} | {comp} | {txt} |")
        print("\n| Problema | Logro |")
        print("|---|---|")
    else:
        print(f"exámenes={n}  nota_media={sum(notas)/n:.2f}/{escala:g}  con_{0.6*escala:.1f}_o_más={aprobados}")
        for prob, pid, mx, lg, ceros, comp, txt in filas:
            print(f"{pid:6} max={mx:3}  logro={lg:5.1f} %  ceros={ceros}  completos={comp}")
    for prob in sorted({f[0] for f in filas}):
        ids = [f for f in filas if f[0] == prob]
        mx = sum(f[2] for f in ids)
        lg = sum(f[3] * f[2] for f in ids) / mx
        print(f"| P{prob} | {pct(lg)} |" if args.markdown else f"P{prob}     logro={lg:5.1f} %")
    if tipos:
        if args.markdown:
            print("\n| Tipo de error | Apartados |\n|---|---|")
        for k, v in sorted(tipos.items(), key=lambda kv: -kv[1]):
            print(f"| {k} | {v} |" if args.markdown else f"tipo {k}: {v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
