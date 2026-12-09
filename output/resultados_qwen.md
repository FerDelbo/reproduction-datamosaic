Execuções: 20261122_110318_qwen2.5:14b_per_doc_EAE_warm, 20261122_110916_qwen2.5:14b_per_doc_noEAE_warm, 20261122_111418_qwen2.5:14b_per_doc_EAE_warmfill

## Cell F1 (agregado: __ALL__ ou tabela única)

| caso | EAE cold | EAE warm | noEAE cold | noEAE warm | EAE+ablação cold | EAE+ablação warm |
|---|---|---|---|---|---|---|
| CommonGovernment/doc1 | 98.25 | 98.25 | 98.25 | 98.25 | 98.25 | 97.81 |
| CommonGovernment/doc2 | 100.0 | 100.0 | 98.83 | 98.83 | 98.83 | 98.83 |
| CommonGovernment/d3_sem_instancias | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Corporations_1/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Corporations_1/doc2 | 81.48 | 81.48 | 81.48 | 81.48 | 87.65 | 87.65 |
| Medicare1/doc1 | 87.18 | 87.18 | 89.74 | 89.74 | 88.46 | 88.46 |
| Medicare1/doc2 | 95.38 | 95.38 | 93.08 | 93.08 | 95.38 | 91.54 |
| CommonGovernment_Normalized/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 99.55 |
| CommonGovernment_Normalized/doc2 | 97.77 | 97.77 | 98.33 | 98.33 | 97.77 | 97.77 |
| CommonGovernment_Normalized/d3_sem_instancias | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Medicare1_Normalized/doc1 | 91.04 | 91.04 | 95.52 | 95.52 | 97.01 | 89.55 |
| Medicare1_Normalized/doc2 | 100.0 | 100.0 | 99.22 | 99.22 | 100.0 | 97.66 |

## Row F1 (agregado)

| caso | EAE cold | EAE warm | noEAE cold | noEAE warm | EAE+ablação cold | EAE+ablação warm |
|---|---|---|---|---|---|---|
| CommonGovernment/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| CommonGovernment/doc2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| CommonGovernment/d3_sem_instancias | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Corporations_1/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Corporations_1/doc2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Medicare1/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Medicare1/doc2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| CommonGovernment_Normalized/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| CommonGovernment_Normalized/doc2 | 97.44 | 97.44 | 100.0 | 100.0 | 97.44 | 97.44 |
| CommonGovernment_Normalized/d3_sem_instancias | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| Medicare1_Normalized/doc1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| Medicare1_Normalized/doc2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |

## Tokens totais

| caso | EAE cold | EAE warm | noEAE cold | noEAE warm | EAE+ablação cold | EAE+ablação warm |
|---|---|---|---|---|---|---|
| CommonGovernment/doc1 | 10169 | 10169 | 10135 | 10135 | 10169 | 14362 |
| CommonGovernment/doc2 | 9107 | 9107 | 9080 | 9080 | 9100 | 13033 |
| CommonGovernment/d3_sem_instancias | 5457 | 5457 | 5445 | 5445 | 5464 | 5464 |
| Corporations_1/doc1 | 5201 | 5201 | 5184 | 5184 | 5201 | 5201 |
| Corporations_1/doc2 | 5349 | 5349 | 5392 | 5392 | 5387 | 5387 |
| Medicare1/doc1 | 11895 | 11895 | 11935 | 11935 | 11888 | 16035 |
| Medicare1/doc2 | 7021 | 7021 | 6991 | 6991 | 7021 | 11296 |
| CommonGovernment_Normalized/doc1 | 34721 | 34721 | 34400 | 34400 | 34788 | 45153 |
| CommonGovernment_Normalized/doc2 | 31942 | 31942 | 31650 | 31650 | 32023 | 42199 |
| CommonGovernment_Normalized/d3_sem_instancias | 17192 | 17192 | 17117 | 17117 | 17274 | 17274 |
| Medicare1_Normalized/doc1 | 12774 | 12774 | 12673 | 12673 | 12907 | 16169 |
| Medicare1_Normalized/doc2 | 9158 | 9158 | 9128 | 9128 | 9158 | 12728 |

## Violações encontradas / enviadas ao warm start

| caso | EAE warm | noEAE warm | EAE+ablação warm |
|---|---|---|---|
| CommonGovernment/doc1 | 37/0 | 37/0 | 1/1 |
| CommonGovernment/doc2 | 25/0 | 25/0 | 1/1 |
| CommonGovernment/d3_sem_instancias | 0/0 | 0/0 | 0/0 |
| Corporations_1/doc1 | 1/0 | 1/0 | 0/0 |
| Corporations_1/doc2 | 3/0 | 3/0 | 0/0 |
| Medicare1/doc1 | 12/0 | 12/0 | 6/6 |
| Medicare1/doc2 | 21/0 | 21/0 | 6/6 |
| CommonGovernment_Normalized/doc1 | 37/0 | 37/0 | 5/5 |
| CommonGovernment_Normalized/doc2 | 32/0 | 33/0 | 8/8 |
| CommonGovernment_Normalized/d3_sem_instancias | 3/0 | 1/0 | 0/0 |
| Medicare1_Normalized/doc1 | 12/0 | 13/0 | 5/5 |
| Medicare1_Normalized/doc2 | 21/0 | 21/0 | 5/5 |
