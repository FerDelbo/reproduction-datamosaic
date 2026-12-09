#!/usr/bin/env python3
"""Junta várias execuções do evaluate_entity_extraction.py numa tabela para o artigo.

Lê o metrics.csv de cada pasta de execução (output/entity_eval/<run_id>/), usa só a linha
__ALL__ de cada caso (decisão do artigo: agregado de todas as tabelas, inclusive no
schema normalizado) e monta, por caso, as colunas <config> cold / <config> warm.

A configuração vem do nome da pasta: ..._EAE_warm, ..._noEAE_warm, ..._EAE_warmfill
(ablação: --warm-fill-missing). Cold e warm de cada configuração saem da MESMA execução.

Uso:
  python scripts/summarize_results.py output/entity_eval/<run1> output/entity_eval/<run2> ...
  python scripts/summarize_results.py --latest --model qwen2.5-32b-32k   # última execução de cada config
Opções: --out resultados.md (grava também em arquivo)
"""
import argparse
import csv
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EVAL = ROOT / "output" / "entity_eval"


def label_of(run_dir: Path) -> str:
    n = run_dir.name
    eae = "noEAE" if "_noEAE" in n else "EAE"
    return f"{eae}+ablação" if n.endswith("_warmfill") else eae


def latest_runs(model: str):
    best = {}
    for d in sorted(EVAL.iterdir()):
        if d.is_dir() and f"_{model.replace('/', '-')}_" in d.name and (d / "metrics.csv").exists():
            best[label_of(d)] = d  # sorted por timestamp -> fica a última
    return list(best.values())


def load(run_dir: Path):
    """Uma linha por (caso, start): __ALL__ nos schemas normalizados; nos casos de tabela única
    (flat) o metrics.csv não gera __ALL__, então a própria linha da tabela é o agregado."""
    with open(run_dir / "metrics.csv", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    has_all = {(r["case"], r.get("start")) for r in rows if r["table"] == "__ALL__"}
    return [r for r in rows if r["table"] == "__ALL__" or (r["case"], r.get("start")) not in has_all]


def fmt(v):
    return "" if v in (None, "") else v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs", nargs="*", type=Path)
    ap.add_argument("--latest", action="store_true")
    ap.add_argument("--model")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    runs = latest_runs(a.model) if a.latest else a.runs
    if not runs:
        raise SystemExit("nenhuma execução encontrada (passe as pastas ou --latest --model <nome>)")

    cols, cell, rowf, tok, viol = [], {}, {}, {}, {}
    cases = OrderedDict()
    for d in runs:
        lab = label_of(d)
        for r in load(d):
            col = f"{lab} {r.get('start') or 'cold'}"
            if col not in cols:
                cols.append(col)
            cases[r["case"]] = True
            k = (r["case"], col)
            cell[k], rowf[k], tok[k] = r["cell_f1"], r["row_f1"], r["total_tokens"]
            viol[k] = f"{r.get('violations_found', '')}/{r.get('violations_sent', '')}" if r.get("start") == "warm" else ""

    out = [f"Execuções: {', '.join(d.name for d in runs)}", ""]
    for title, data in (("Cell F1 (agregado: __ALL__ ou tabela única)", cell), ("Row F1 (agregado)", rowf), ("Tokens totais", tok)):
        out += [f"## {title}", "", "| caso | " + " | ".join(cols) + " |", "|---|" + "---|" * len(cols)]
        for c in cases:
            out.append(f"| {c} | " + " | ".join(fmt(data.get((c, col))) for col in cols) + " |")
        out.append("")
    wcols = [c for c in cols if c.endswith("warm")]
    if wcols:
        out += ["## Violações encontradas / enviadas ao warm start", "",
                "| caso | " + " | ".join(wcols) + " |", "|---|" + "---|" * len(wcols)]
        for c in cases:
            out.append(f"| {c} | " + " | ".join(viol.get((c, col), "") for col in wcols) + " |")
    text = "\n".join(out) + "\n"
    print(text)
    if a.out:
        a.out.write_text(text, encoding="utf-8")
        print(f"gravado em {a.out}")


if __name__ == "__main__":
    main()
