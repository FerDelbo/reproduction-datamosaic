#!/usr/bin/env python3
"""Desenho MANUAL dos schemas normalizados (3FN) a partir dos schemas flat.

Regra usada (só formas normais, sem decisões de modelagem dimensional):
  1FN  todos os atributos já são atômicos nos três flats (nada a fazer).
  2FN  nenhum atributo não-chave depende de PARTE de uma chave composta.
  3FN  nenhum atributo não-chave depende transitivamente da chave, i.e. para toda DF
       X -> A com X não-superchave, A vai para uma tabela própria com chave X.

Uma DF só entra no desenho se (a) faz sentido no domínio E (b) não é contradita pelos
dados reais do Public BI Benchmark (conflitos entre valores NÃO nulos; diferenças só de
maiúsculas/minúsculas são contadas à parte). As DFs candidatas que os dados derrubam
estão listadas em REJECTED, com a evidência, para o texto do artigo.

Atributos DERIVADOS (calculados a partir de outros atributos da mesma linha, ex.
year/quarter a partir de signeddate, os campos Calculation_* do Tableau) não geram
tabela: ficam na tabela da linha e são marcados como derivados no metadata. Decompor
signeddate -> (year, quarter) é tecnicamente exigido pela 3FN e está registrado como
alternativa em `derived_attributes`.

Uso:  python scripts/normalized_schemas.py      (grava os schema_*_normalized.json)
"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "dataset"

# ---------------------------------------------------------------------------
# CommonGovernment  (evidência: primeiras 2.000.000 linhas de CommonGovernment_1.csv)
# ---------------------------------------------------------------------------
COMMONGOV = {
    "flat": "CommonGovernment/schema.json",
    "out": "CommonGovernment/schema_commongov_normalized.json",
    "tables": [
        # nome, PK, demais campos, FKs {campo: (tabela, campo)}
        ("AwardType", ["award_type_code"], ["award_type", "award_type_key"], {}),
        ("Bureau", ["agency_code", "bureau_code"], ["bureau_name"], {}),
        ("FundingDepartment", ["code"], ["short_name", "description"], {}),
        ("FundingAgency", ["funding_agency_key"], ["funding_agency", "funding_agency_name", "code"],
         {"code": ("FundingDepartment", "code")}),
        ("Category", ["level2_category"], ["level1_category"], {}),
        ("ProductServiceCode", ["psc_code"],
         ["prod_or_serv_code", "prod_or_serv_code_desc", "psc_key", "psc_code_description", "level2_category"],
         {"level2_category": ("Category", "level2_category")}),
        ("Naics", ["naics_code"], ["naics_name"], {}),
        ("ReferencedIDV", ["refidvid_agencyid", "refidvid_piid"], ["whocanuse"], {}),
        ("Contract", ["RecordID"], None,  # None = todos os campos restantes do flat
         {"award_type_code": ("AwardType", "award_type_code"),
          "agency_code": ("Bureau", "agency_code"),
          "bureau_code": ("Bureau", "bureau_code"),
          "funding_agency_key": ("FundingAgency", "funding_agency_key"),
          "psc_code": ("ProductServiceCode", "psc_code"),
          "naics_code": ("Naics", "naics_code"),
          "refidvid_agencyid": ("ReferencedIDV", "refidvid_agencyid"),
          "refidvid_piid": ("ReferencedIDV", "refidvid_piid")}),
    ],
    "functional_dependencies": [
        {"fd": "award_type_code -> award_type, award_type_key", "evidence": "7 chaves, 0 conflitos"},
        {"fd": "agency_code, bureau_code -> bureau_name", "evidence": "173 chaves, 0 conflitos (bureau_code sozinho: 30 de 84 chaves em conflito)"},
        {"fd": "funding_agency_key <-> funding_agency -> funding_agency_name", "evidence": "49 chaves, 0 conflitos entre não nulos"},
        {"fd": "funding_agency -> code", "evidence": "58 chaves, 0 conflitos: code/short_name/description descrevem o órgão FINANCIADOR"},
        {"fd": "code -> short_name, description", "evidence": "56 chaves, 0 conflitos"},
        {"fd": "psc_code -> prod_or_serv_code, prod_or_serv_code_desc, psc_key, psc_code_description, level2_category", "evidence": "1.594 chaves, 0 conflitos; psc_code == prod_or_serv_code em 100% das linhas"},
        {"fd": "level2_category -> level1_category", "evidence": "50 chaves, 0 conflitos"},
        {"fd": "naics_code -> naics_name", "evidence": "1.207 chaves, 0 conflitos"},
        {"fd": "refidvid_agencyid, refidvid_piid -> whocanuse", "evidence": "49.422 chaves; 20 em conflito, todos só de caixa ('Only My Agency' vs 'ONLY MY AGENCY')"},
    ],
    "rejected": [
        {"fd": "agency_code -> ag_name, short_name, code", "evidence": "21 de 47 chaves em conflito (272.127 linhas)"},
        {"fd": "a_aid_acontid_agencyid -> agency_code", "evidence": "15 de 179 chaves em conflito (392.302 linhas)"},
        {"fd": "code -> ag_name", "evidence": "48 de 56 chaves em conflito; ag_name não pertence ao órgão financiador"},
        {"fd": "vend_dunsnumber -> vend_vendorname", "evidence": "10.113 de 72.882 DUNS com nomes diferentes (nome registrado por ação contratual)"},
        {"fd": "contractingofficeagencyid -> co_name, co_state", "evidence": "76 de 172 chaves em conflito: o id é do ÓRGÃO, não do escritório"},
        {"fd": "co_name -> co_state", "evidence": "70 de 3.092 nomes em estados diferentes"},
        {"fd": "a_aid_acontid_agencyid, a_aid_acontid_piid -> contract_num, vend_dunsnumber, naics_code", "evidence": "119.045 conflitos: cada linha é uma ação contratual, não um contrato"},
    ],
    "derived_attributes": [
        {"attrs": "contract_signeddate, year, quarter", "from": "signeddate",
         "evidence": "signeddate -> year, quarter, contract_signeddate: 833 chaves, 0 conflitos",
         "note": "mantidos em Contract (atributos derivados). Alternativa 3FN estrita: tabela SigningDate(signeddate PK, contract_signeddate, year, quarter)."},
    ],
}

# ---------------------------------------------------------------------------
# Medicare1  (evidência: arquivo inteiro Medicare1_1.csv, 8.645.072 linhas)
# ---------------------------------------------------------------------------
MEDICARE = {
    "flat": "medicare1/schema.json",
    "out": "medicare1/schema_medicare_normalized.json",
    "tables": [
        ("Provider", ["NPI"],
         ["NPPES_PROVIDER_FIRST_NAME", "NPPES_PROVIDER_LAST_ORG_NAME", "NPPES_PROVIDER_CITY",
          "NPPES_PROVIDER_STATE", "SPECIALTY_DESC", "DESCRIPTION_FLAG"], {}),
        ("Prescription", ["NPI", "DRUG_NAME", "GENERIC_NAME"], None,
         {"NPI": ("Provider", "NPI")}),
    ],
    "functional_dependencies": [
        {"fd": "NPI -> NPPES_PROVIDER_FIRST_NAME, NPPES_PROVIDER_LAST_ORG_NAME, NPPES_PROVIDER_CITY, NPPES_PROVIDER_STATE, SPECIALTY_DESC, DESCRIPTION_FLAG",
         "evidence": "640.119 NPIs, 0 conflitos; (NPI, DRUG_NAME, GENERIC_NAME) único nas 8.645.072 linhas (dependência PARCIAL da chave (NPI, DRUG_NAME, GENERIC_NAME) -> viola 2FN)"},
    ],
    "rejected": [
        {"fd": "DRUG_NAME -> GENERIC_NAME", "evidence": "50 de 1.655 nomes com mais de um genérico (ex.: FAMOTIDINE, INSULIN SYRINGE); por isso GENERIC_NAME faz parte da chave e não há tabela Drug"},
        {"fd": "NPPES_PROVIDER_CITY -> NPPES_PROVIDER_STATE", "evidence": "nome de cidade não identifica cidade (ex.: Springfield em vários estados)"},
    ],
    "derived_attributes": [
        {"attrs": "Calculation_3170826185336909, Calculation_3170826185505725, Calculation_7130826185400024, Calculation_9030826185528129, Calculation_6710826185428006, Avg Day Supply/Bene (bin)",
         "from": "medidas da própria linha (TOTAL_DAY_SUPPLY, TOTAL_DRUG_COST, BENE_COUNT)",
         "note": "campos calculados do Tableau; mantidos em Prescription."},
    ],
}

# ---------------------------------------------------------------------------
# Corporations_1: NENHUMA DF não trivial sobrevive -> o flat já está em 3FN.
# ---------------------------------------------------------------------------
CORPORATIONS_NOTE = {
    "rejected": [
        {"fd": "country -> region_or_continent", "evidence": "amostra de 135 linhas: israel -> {Asia, AS}, india -> {Asia, AS, 0.0}; e região preenchida com país nulo (EU, SA, AS) -> decompor perderia valores"},
        {"fd": "city -> metro_area / headquarters_region", "evidence": "nome de cidade não identifica cidade (winnetka -> los angeles; hamilton -> boston)"},
        {"fd": "funding_round -> funding_status", "evidence": "só 2 valores na amostra; sem base semântica"},
    ],
    "candidate_keys": ["record_id", "organization_id"],
}


def build(spec: dict) -> dict:
    flat = json.loads((ROOT / spec["flat"]).read_text(encoding="utf-8"))
    flat_fields = {f["name"]: f for f in flat["tables"][0]["fields"]}
    used = set()
    for _, pk, rest, _ in spec["tables"]:
        if rest is not None:
            used.update(rest)
    tables, relations = [], []
    for i, (name, pk, rest, fks) in enumerate(spec["tables"], 1):
        if rest is None:
            # raiz: tudo que não é atributo não-chave de outra tabela (FKs permanecem)
            rest = [c for c in flat_fields if c not in used and c not in pk]
        fields = []
        for c in pk + rest:
            f = copy.deepcopy(flat_fields[c])
            cons = dict(f.get("constraints") or {})
            cons.pop("primary_key", None)
            cons.pop("foreign_key", None)
            if c in pk:
                cons["primary_key"] = True
                cons["nullable"] = False
            if c in fks:
                cons["foreign_key"] = True
                t, col = fks[c]
                f["description"] = f"References {t}.{col}. " + f.get("description", "")
                relations.append({"id": f"ref_{len(relations) + 1}", "type": "many-to-one",
                                  "from": {"table": name, "field": c}, "to": {"table": t, "field": col}})
            f["constraints"] = cons
            fields.append(f)
        tables.append({"id": f"table_{i}", "name": name, "type": "entity", "fields": fields})
    return {
        "metadata": {
            "version": "2.0.0",
            "generator": "scripts/normalized_schemas.py (desenho manual, 3FN)",
            "derived_from": spec["flat"],
            "tables_count": len(tables), "relations_count": len(relations),
            "normalization": {k: spec[k] for k in ("functional_dependencies", "rejected", "derived_attributes")},
        },
        "tables": tables, "relations": relations, "rules": [],
    }


def main():
    for spec in (COMMONGOV, MEDICARE):
        s = build(spec)
        (ROOT / spec["out"]).write_text(json.dumps(s, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{spec['out']}: " + ", ".join(f"{t['name']}({len(t['fields'])})" for t in s["tables"]))


if __name__ == "__main__":
    main()
