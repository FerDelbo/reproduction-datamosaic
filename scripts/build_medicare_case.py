#!/usr/bin/env python3
"""Gera schema flat e gabaritos do caso Medicare1 a partir de linhas do Medicare1_1.csv.

Fonte: Public BI Benchmark (cwida/public_bi_benchmark), tabela Medicare1_1 — 26 colunas,
separador '|', sem cabeçalho, 'null' = nulo. Os nomes/tipos das colunas vêm de
benchmark/Medicare1/tables/Medicare1_1.table.sql.

As linhas abaixo foram copiadas verbatim do CSV (localizadas por NPI com grep) para que o
gabarito seja reproduzível sem reler o arquivo de 1,7 GB.

Uso:  python scripts/build_medicare_case.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "dataset" / "medicare1"

# (nome, tipo no schema, nullable, descrição)
COLUMNS = [
    ("BENE_COUNT", "INTEGER", False, "Number of distinct Medicare Part D beneficiaries who received the drug from this prescriber"),
    ("BENE_COUNT_GE65", "INTEGER", True, "Number of distinct beneficiaries aged 65 or older; null when suppressed"),
    ("BENE_COUNT_GE65_REDACT_FLAG", "VARCHAR(1)", True, "Suppression flag for BENE_COUNT_GE65 ('*' = suppressed because fewer than 11 beneficiaries); null when not suppressed"),
    ("Calculation_3170826185336909", "DECIMAL(18,15)", False, "Tableau calculated field: average day supply per beneficiary (TOTAL_DAY_SUPPLY / BENE_COUNT)"),
    ("Calculation_3170826185505725", "DECIMAL(20,10)", False, "Tableau calculated field: drug cost per beneficiary (equals TOTAL_DRUG_COST / BENE_COUNT for most generic drugs; a quarter of that value for some brand drugs)"),
    ("Calculation_7130826185400024", "DECIMAL(20,10)", False, "Tableau calculated field: total drug cost per beneficiary (TOTAL_DRUG_COST / BENE_COUNT)"),
    ("Calculation_9030826185528129", "DECIMAL(20,10)", False, "Tableau calculated field: drug cost per day of supply (TOTAL_DRUG_COST / TOTAL_DAY_SUPPLY; a quarter of that value for some brand drugs)"),
    ("DESCRIPTION_FLAG", "VARCHAR(1)", False, "Source of the prescriber specialty description ('S' = derived from Medicare claims, 'T' = from the NPPES taxonomy)"),
    ("DRUG_NAME", "VARCHAR(30)", True, "Name of the drug as dispensed (brand or generic name)"),
    ("GE65_REDACT_FLAG", "VARCHAR(1)", True, "Suppression flag for the 65+ claim, day-supply and cost measures; null when not suppressed"),
    ("GENERIC_NAME", "VARCHAR(30)", True, "Generic (chemical) name of the drug"),
    ("NPI", "INTEGER", False, "National Provider Identifier of the prescriber"),
    ("NPPES_PROVIDER_CITY", "VARCHAR(28)", False, "City of the prescriber as registered in NPPES"),
    ("NPPES_PROVIDER_FIRST_NAME", "VARCHAR(20)", True, "First name of the prescriber"),
    ("NPPES_PROVIDER_LAST_ORG_NAME", "VARCHAR(67)", True, "Last name of the prescriber (or organization name)"),
    ("NPPES_PROVIDER_STATE", "VARCHAR(2)", False, "Two-letter state code of the prescriber"),
    ("Number of Records", "INTEGER", False, "Tableau extract row-count artifact, always 1 per row"),
    ("SPECIALTY_DESC", "VARCHAR(65)", False, "Medical specialty of the prescriber"),
    ("TOTAL_CLAIM_COUNT", "INTEGER", False, "Number of Part D claims, including refills, for the drug"),
    ("TOTAL_CLAIM_COUNT_GE65", "INTEGER", True, "Number of claims for beneficiaries aged 65 or older"),
    ("TOTAL_DAY_SUPPLY", "INTEGER", False, "Total days of supply dispensed across all claims"),
    ("TOTAL_DAY_SUPPLY_GE65", "INTEGER", True, "Total days of supply for beneficiaries aged 65 or older"),
    ("TOTAL_DRUG_COST", "DECIMAL(12,2)", False, "Total amount paid for the drug across all claims, in US dollars"),
    ("TOTAL_DRUG_COST_GE65", "DECIMAL(12,2)", True, "Total drug cost for beneficiaries aged 65 or older, in US dollars"),
    ("Calculation_6710826185428006", "INTEGER", False, "Tableau calculated 0/1 flag (meaning not documented in the source)"),
    ("Avg Day Supply/Bene (bin)", "INTEGER", False, "Tableau bin of the average day supply per beneficiary (floor of Calculation_3170826185336909 / 10)"),
]
PK = ["NPI", "DRUG_NAME", "GENERIC_NAME"]

# Linhas verbatim do Medicare1_1.csv (escolhidas por terem nulos e valores absurdos reais)
DOC1 = [  # um prescritor (Rainbow City, AL), três medicamentos
    # OXYCONTIN: 367 dias de tratamento por paciente em um ano; zero idosos (zero real, não suprimido)
    "11|0|null|367.363636363636|2423.03727272727|9692.14909090909|6.59574610244989|S|OXYCONTIN|null|OXYCODONE HCL|1619177763|RAINBOW CITY|ADAM|ALTERMAN|AL|1|Family Practice|142|0|4041|0|106613.64|0|0|36",
    # CARISOPRODOL: contagem de idosos suprimida (*), medidas de idosos publicadas
    "28|null|*|275.821428571429|179.533214285714|179.533214285714|0.650903793862489|S|CARISOPRODOL|null|CARISOPRODOL|1619177763|RAINBOW CITY|ADAM|ALTERMAN|AL|1|Family Practice|273|57|7723|1550|5026.93|1361.24|0|27",
    # AZITHROMYCIN: tudo de idosos suprimido (* nos dois flags -> 4 nulos)
    "24|null|*|5|9.53291666666667|9.53291666666667|1.90658333333333|S|AZITHROMYCIN|*|AZITHROMYCIN|1619177763|RAINBOW CITY|ADAM|ALTERMAN|AL|1|Family Practice|25|null|120|null|228.79|null|0|0",
]
DOC2 = [  # quatro prescritores, cinco linhas
    # organização (sem primeiro nome)
    "11|11|null|20.5454545454545|30.1345454545455|30.1345454545455|1.46672566371681|S|KETOCONAZOLE|null|KETOCONAZOLE|1184852063|MOBILE|null|PROVIDENCE HEALTHCARE SERVICES, INC.|AL|1|Dermatology|15|15|226|226|331.48|331.48|0|2",
    # cidade com CEP grudado; marca com fator 1/4 e flag = 1
    "31|14|null|135.064516129032|985.196209677419|3940.78483870968|7.29426379269167|S|RENVELA|null|SEVELAMER CARBONATE|1326024084|CASTRO VALLEY 94546|ARCHANA|AGGARWAL|CA|1|Nephrology|123|66|4187|2116|122164.33|50716.27|1|13",
    # supressão complementar (#) em tudo de idosos
    "12|null|#|194.083333333333|171.413333333333|171.413333333333|0.883194504079004|S|CALCITRIOL|#|CALCITRIOL|1326024084|CASTRO VALLEY 94546|ARCHANA|AGGARWAL|CA|1|Nephrology|41|null|2329|null|2056.96|null|0|19",
    # absurdo: vitamina pré-natal para idosos, US$ 0,77 por 2310 dias
    "20|null|#|115.5|0.0385|0.0385|0.000333333333333333|S|VOL-PLUS|null|PNV WITH CA,NO.71/IRON/FA|1639145212|MONROE|HYUN|STEWARD|MI|1|Family Practice|77|62|2310|1860|0.77|0.62|0|11",
    # especialidade vinda da taxonomia (T); zeros reais de idosos
    "13|0|null|203.307692307692|82.8815384615385|82.8815384615385|0.407665531592887|T|PAROXETINE HCL|null|PAROXETINE HCL|1316950058|FRESNO|SARAH|MORGAN|CA|1|Psychiatry & Neurology|77|0|2643|0|1077.46|0|0|20",
]


def parse(line: str) -> dict:
    vals = line.split("|")
    assert len(vals) == len(COLUMNS), len(vals)
    row = {}
    for (name, typ, _, _), raw in zip(COLUMNS, vals):
        if raw == "null":
            row[name] = None
        elif typ == "INTEGER":
            row[name] = int(raw)
        elif typ.startswith("DECIMAL"):
            row[name] = float(raw)
        else:
            row[name] = raw
    return row


def schema() -> dict:
    fields = []
    for name, typ, nullable, desc in COLUMNS:
        c = {"nullable": nullable and name not in PK}
        if name in PK:
            c["primary_key"] = True
        fields.append({"name": name, "type": typ, "constraints": c, "description": desc})
    return {
        "metadata": {"version": "1.0.0", "generator": "scripts/build_medicare_case.py",
                     "source": "Public BI Benchmark - Medicare1_1 (Medicare Part D Prescriber data)",
                     "tables_count": 1, "relations_count": 0,
                     "primary_key_note": "Natural composite key (NPI, DRUG_NAME, GENERIC_NAME): unique in all "
                                         "8,645,072 source rows; DRUG_NAME does not determine GENERIC_NAME."},
        "tables": [{"id": "table_1", "name": "Medicare1", "type": "entity", "fields": fields}],
        "relations": [], "rules": [],
    }


def main():
    (ROOT / "schema.json").write_text(json.dumps(schema(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for name, lines in (("answer.json", DOC1), ("answer2.json", DOC2), ("answerALL.json", DOC1 + DOC2)):
        rows = [parse(l) for l in lines]
        (ROOT / name).write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{name}: {len(rows)} linhas")


if __name__ == "__main__":
    main()
