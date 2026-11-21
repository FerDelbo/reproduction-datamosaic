#!/usr/bin/env python3
"""Gera os gabaritos do caso CommonGovernment a partir de linhas REAIS do CommonGovernment_1.csv.

Fonte: Public BI Benchmark, tabela CommonGovernment_1 — 56 colunas, separador '|', sem
cabeçalho. A ordem das colunas é a do schema.json sem o RecordID (campo sintético).

As linhas abaixo foram copiadas verbatim do CSV (sed -n '<linha>p'), para que o gabarito
seja reproduzível sem reler o arquivo de 8,8 GB. RecordID = número da linha no CSV.

Convenções do gabarito (iguais às do resto do projeto):
  - espaços de preenchimento à direita/esquerda são removidos (artefato de largura fixa);
  - campo vazio, 'null' e 'NULL' (o token inteiro) -> null. Um valor que só CONTÉM a
    palavra (ex.: vendedor "COLLINS AND NULL APPRAISALS INC") é mantido;
  - INTEGER -> int; DECIMAL -> float ('2.19e+05' -> 219000.0); VARCHAR fica texto,
    inclusive sujeira real ('amp;', 'AMP;', espaços duplos, nomes truncados, flags 5/3/-1).

Uso:  python scripts/build_commongov_case.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "dataset" / "CommonGovernment"

# doc1 — instâncias completas (nenhum campo vazio) que COMPARTILHAM entidades,
# para que o schema normalizado teste deduplicação:
#   32 e 33: duas ordens da Marinha no mesmo dia, mesmo IDV N4008007D0374, mesmo fornecedor;
#   100 e 46303: GSA e FEMA comprando energia da mesma NSTAR pelo mesmo IDV da GSA
#                (mesmo PSC S112, mesmo NAICS 221112, órgãos diferentes).
DOC1 = {
    32: '1|9700|7168|DEPARTMENT OF NAVY                                |17|0|DELIVERY ORDER|C|3|2.068e+04|2.068e+04|00|DEPT OF THE NAVY                        |C|NAV FAC ENGINEERING CMD WASHINGTON          |DC|17|N4008007D0374                                     |2009-10-01 00:00:00 |1700|87990|87990|DEPARTMENT OF NAVY                      |5|3|0|17  |1300227316|DEPARTMENT OF NAVY                      |0|0|0|FACILITIES & CONSTRUCTION|CONSTRUCTION RELATED SERVICES|561210|FACILITIES SUPPORT SERVICES        |2.068e+04|2.068e+04|0|0|7168                                              |C111|BLDGS  AMP; FAC / ADMIN  AMP; SVC B|C111|C111 (BLDGS & FAC / ADMIN & SVC BLDGS)|-1652995888|1|9700|N4008007D0374|NAVY|2009-10-01 00:00:00|O|858888761|EMCOR GOVERNMENT SERVICES, INC.|ONLY MY AGENCY|2010',
    33: '1|9700|7169|DEPARTMENT OF NAVY                                |17|0|DELIVERY ORDER|C|3|1.705e+04|1.705e+04|00|DEPT OF THE NAVY                        |C|NAV FAC ENGINEERING CMD WASHINGTON          |DC|17|N4008007D0374                                     |2009-10-01 00:00:00 |1700|87990|87990|DEPARTMENT OF NAVY                      |5|3|0|17  |1300227316|DEPARTMENT OF NAVY                      |0|0|0|FACILITIES & CONSTRUCTION|CONSTRUCTION RELATED SERVICES|561210|FACILITIES SUPPORT SERVICES        |1.705e+04|1.705e+04|0|0|7169                                              |C111|BLDGS  AMP; FAC / ADMIN  AMP; SVC B|C111|C111 (BLDGS & FAC / ADMIN & SVC BLDGS)|-1652995888|1|9700|N4008007D0374|NAVY|2009-10-01 00:00:00|O|858888761|EMCOR GOVERNMENT SERVICES, INC.|ONLY MY AGENCY|2010',
    100: '1|4740|GSP0110BW0016|GENERAL SERVICES ADMINISTRATION                   |47|0|DELIVERY ORDER|C|3|1736712|722928|40|PUBLIC BUILDINGS SERVICE                |C|GSA/PUBLIC BUILDINGS SERVICE                |MA|47|GS00P08BSD0574                                    |2009-11-02 00:00:00 |4740|85520|85520|GENERAL SERVICES ADMINISTRATION         |5|-1|0|47  |1300229616|GENERAL SERVICES ADMINISTRATION         |0|0|0|FACILITIES & CONSTRUCTION|FACILITY RELATED SERVICES|221112|FOSSIL FUEL ELECTRIC POWER GENERATI|0|125712|0|125712|GSP0110BW0016                                     |S112|ELECTRIC SERVICES                  |S112|S112 (UTILITIES- ELECTRIC)|-1653005308|1|4740|GS00P08BSD0574|GSA|2009-11-02 00:00:00|O|006951552|NSTAR ELECTRIC COMPANY|ALL AGENCIES                                      |2010',
    46303: '1|7022|HSFEMW11J0012|DEPARTMENT OF HOMELAND SECURITY                   |70|6895069|DELIVERY ORDER|C|3|1e+05|1e+05|22|FEDERAL EMERGENCY MANAGEMENT AGENCY     |C|MT. WEATHER SECTION                         |VA|70|GS00P08BSD0574                                    |2010-11-08 00:00:00 |7022|0|0|DEPARTMENT OF HOMELAND SECURITY         |5|3|0|70  |1300232916|DEPARTMENT OF HOMELAND SECURITY         |0|0|0|FACILITIES & CONSTRUCTION|FACILITY RELATED SERVICES|221112|FOSSIL FUEL ELECTRIC POWER GENERATI|0|1e+05|0|1e+05|HSFEMW11J0012                                     |S112|ELECTRIC SERVICES                  |S112|S112 (UTILITIES- ELECTRIC)|-1653005308|1|4740|GS00P08BSD0574|DHS|2010-11-08 00:00:00|O|006951552|NSTAR ELECTRIC COMPANY                                                                              |ALL AGENCIES                                      |2011',
}

# doc2 — nulos reais e sujeira real:
#   1 e 15: chamada de BPA da VA e uma DESOBRIGAÇÃO (valor negativo) sob o mesmo BPA
#           VA260BP0003; código e nome do órgão financiador em branco na fonte;
#   8214233: DOJ com 'null' literal em contract_num e refidvid_piid, refidvid_agencyid e
#           whocanuse vazios, 'amp;' no nome do escritório e um fornecedor cujo nome
#           contém a palavra NULL (valor legítimo, não é nulo).
DOC2 = {
    1: '1|3600|VA687C00008|DEPARTMENT OF VETERANS AFFAIRS                    |36|0|BPA CALL|A|1|0|2.19e+05|00|VETERANS AFFAIRS, DEPARTMENT OF         |A|260-NETWORK CONTRACT OFFICE 20              |WA|36|VA260BP0003                                       |2009-10-01 00:00:00 |3600|87990|87990|DEPARTMENT OF VETERANS AFFAIRS          |-1|-1|0|    |1300229226|                                        |0|0|0|INDUSTRIAL PRODUCTS & SERVICES|TEST & MEASUREMENT SUPPLIES|423450|MEDICAL, DENTAL, AND HOSPITAL EQUIP|2.19e+05|2.19e+05|0|0|VA687C00008                                       |6630|CHEMICAL ANALYSIS INSTRUMENTS      |6630|6630 (CHEMICAL ANALYSIS INSTRUMENTS)|-1653004078|1|3600|VA260BP0003|VA|2009-10-01 00:00:00|O|001824663|ROCHE DIAGNOSTICS CORPORATION|ONLY MY AGENCY|2010',
    15: '1|3600|VA692C95004|DEPARTMENT OF VETERANS AFFAIRS                    |36|0|BPA CALL|A|1|0|-2330.76|00|VETERANS AFFAIRS, DEPARTMENT OF         |A|260-NETWORK CONTRACT OFFICE 20              |WA|36|VA260BP0003                                       |2009-12-28 00:00:00 |3600|87990|87990|DEPARTMENT OF VETERANS AFFAIRS          |-1|-1|0|    |1300229226|                                        |0|0|0|MEDICAL|MEDICAL EQUIPMENT AND ACCESSORIES AND SUPPLIES|423450|MEDICAL, DENTAL, AND HOSPITAL EQUIP|-2330.76|-2330.76|0|0|VA692C95004                                       |Q301|LABORATORY TESTING SERVICES        |Q301|Q301 (MEDICAL- LABORATORY TESTING)|-1652973768|1|3600|VA260BP0003|VA|2009-12-28 00:00:00|O|001824663|ROCHE DIAGNOSTICS CORPORATION|ONLY MY AGENCY|2010',
    8214233: '1|1501|DJJ14WENR010056|DEPARTMENT OF JUSTICE                             |15|0|PURCHASE ORDER|B|2|8.04e+04|8.04e+04|01|OFFICES, BOARDS AND DIVISIONS           |B|ENVIRONMENTAL amp;NATURAL RESOURCES DIVISION|DC|15|null|2014-01-28 00:00:00 |1501|60800|60800|DEPARTMENT OF JUSTICE                   |5|3|0|15  |1300227046|DEPARTMENT OF JUSTICE                   |0|0|0|PROFESSIONAL SERVICES|LEGAL SERVICES|541199|ALL OTHER LEGAL SERVICES           |8.04e+04|8.04e+04|0|0|DJJ14WENR010056                                   |R424|SUPPORT- PROFESSIONAL: EXPERT WITNE|R424|R424 (SUPPORT- PROFESSIONAL: EXPERT WITNESS)|-1652957848|2| |null|DOJ|2014-01-28 00:00:00|S|804412112|COLLINS AND NULL APPRAISALS INC| |2014',
}

# Distrator citado no doc2 mas FORA do gabarito (linha 121: deobrigação da Força Aérea,
# TRW INC, whocanuse 'null'). Guardado só para documentação.
DISTRACTOR = {
    121: '1|9700|0099|DEPARTMENT OF AIR FORCE                           |57|0|DELIVERY ORDER|C|3|0|0|00|DEPT OF THE AIR FORCE                   |C|FA8621  AFLCMC WNSK                         |OH|57|F3365798D2061                                     |2009-10-27 00:00:00 |5700|87990|87990|DEPARTMENT OF AIR FORCE                 |5|3|0|57  |1300229996|DEPARTMENT OF AIR FORCE                 |0|0|0|PROFESSIONAL SERVICES|TECHNICAL AND ENGINEERING SERVICES (NON-IT)|336413|OTHER AIRCRAFT PARTS AND AUXILIARY |-20959|-20959|0|0|0099                                              |R421|TECHNICAL ASSISTANCE               |R421|R421 (TECHNICAL ASSISTANCE)|-1653017278|1|9700|F3365798D2061|USAF|2009-10-27 00:00:00|O|614227643|TRW INC|null|2010',
}


def schema_fields():
    s = json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))
    return s, s["tables"][0]["fields"]


def parse(line_no: int, raw: str, fields) -> dict:
    vals = raw.split("|")
    assert len(vals) == len(fields) - 1, (line_no, len(vals))
    row = {"RecordID": line_no}
    for f, v in zip(fields[1:], vals):
        v = v.strip()
        if v in ("", "null", "NULL"):
            row[f["name"]] = None
        elif f["type"] == "INTEGER":
            row[f["name"]] = int(v)
        elif f["type"].startswith("DECIMAL"):
            row[f["name"]] = float(v)
        else:
            row[f["name"]] = v
    return row


# Restrições do schema que os dados reais contradizem (vazios na fonte).
NULLABLE_FIX = ["funding_agency_name", "refidvid_agencyid"]


def main():
    s, fields = schema_fields()
    changed = []
    for f in fields:
        c = f.setdefault("constraints", {})
        if f["name"] in NULLABLE_FIX and c.get("nullable") is False:
            c["nullable"] = True
            changed.append(f["name"])
    if changed:
        (ROOT / "schema.json").write_text(json.dumps(s, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("schema.json: nullable=True em", changed)
    for name, doc in (("answer.json", DOC1), ("answer2.json", DOC2), ("answerALL.json", {**DOC1, **DOC2})):
        rows = [parse(n, r, fields) for n, r in doc.items()]
        (ROOT / name).write_text(json.dumps(rows, indent=4, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{name}: {len(rows)} linhas")


if __name__ == "__main__":
    main()
