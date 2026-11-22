| case | table | eae | start | expected_rows | extracted_rows | row_precision | row_recall | row_f1 | cell_precision | cell_recall | cell_f1 | input_tokens | output_tokens | total_tokens | llm_calls | time_s | violations_found | violations_sent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CommonGovernment/doc1 | CommonGovernment | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 98.25 | 98.25 | 98.25 | 7016 | 3153 | 10169 | 1 | 26.76 |  |  |
| CommonGovernment/doc1 | CommonGovernment | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 97.81 | 97.81 | 97.81 | 11145 | 3217 | 14362 | 2 | 28.36 | 1 | 1 |
| CommonGovernment/doc2 | CommonGovernment | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 98.83 | 98.83 | 98.83 | 6756 | 2344 | 9100 | 1 | 19.93 |  |  |
| CommonGovernment/doc2 | CommonGovernment | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 98.83 | 98.83 | 98.83 | 10618 | 2415 | 13033 | 2 | 21.44 | 1 | 1 |
| CommonGovernment/d3_sem_instancias | CommonGovernment | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5330 | 134 | 5464 | 1 | 1.99 |  |  |
| CommonGovernment/d3_sem_instancias | CommonGovernment | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5330 | 134 | 5464 | 1 | 1.99 | 0 | 0 |
| Corporations_1/doc1 | Corporations | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4705 | 496 | 5201 | 1 | 4.76 |  |  |
| Corporations_1/doc1 | Corporations | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4705 | 496 | 5201 | 1 | 4.76 | 0 | 0 |
| Corporations_1/doc2 | Corporations | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 87.65 | 87.65 | 87.65 | 4483 | 904 | 5387 | 1 | 7.75 |  |  |
| Corporations_1/doc2 | Corporations | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 87.65 | 87.65 | 87.65 | 4483 | 904 | 5387 | 1 | 7.75 | 0 | 0 |
| Medicare1/doc1 | Medicare1 | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 88.46 | 88.46 | 88.46 | 9148 | 2740 | 11888 | 2 | 22.94 |  |  |
| Medicare1/doc1 | Medicare1 | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 88.46 | 88.46 | 88.46 | 12998 | 3037 | 16035 | 3 | 26.02 | 6 | 6 |
| Medicare1/doc2 | Medicare1 | True | cold | 5 | 5 | 100.0 | 100.0 | 100.0 | 95.38 | 95.38 | 95.38 | 4669 | 2352 | 7021 | 1 | 19.18 |  |  |
| Medicare1/doc2 | Medicare1 | True | warm | 5 | 5 | 100.0 | 100.0 | 100.0 | 91.54 | 91.54 | 91.54 | 8638 | 2658 | 11296 | 2 | 22.39 | 6 | 6 |
| CommonGovernment_Normalized/doc1 | AwardType | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3079 | 115 | 3194 | 1 | 1.5 |  |  |
| CommonGovernment_Normalized/doc1 | Bureau | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3064 | 279 | 3343 | 1 | 2.64 |  |  |
| CommonGovernment_Normalized/doc1 | FundingDepartment | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3063 | 242 | 3305 | 1 | 2.38 |  |  |
| CommonGovernment_Normalized/doc1 | FundingAgency | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3151 | 216 | 3367 | 1 | 2.19 |  |  |
| CommonGovernment_Normalized/doc1 | Category | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2978 | 99 | 3077 | 1 | 1.3 |  |  |
| CommonGovernment_Normalized/doc1 | ProductServiceCode | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3300 | 250 | 3550 | 1 | 2.45 |  |  |
| CommonGovernment_Normalized/doc1 | Naics | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2985 | 215 | 3200 | 1 | 2.19 |  |  |
| CommonGovernment_Normalized/doc1 | ReferencedIDV | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3116 | 292 | 3408 | 1 | 2.74 |  |  |
| CommonGovernment_Normalized/doc1 | Contract | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6030 | 2314 | 8344 | 1 | 19.35 |  |  |
| CommonGovernment_Normalized/doc1 | __ALL__ | True | cold | 22 | 22 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 30766 | 4022 | 34788 | 9 | 36.75 |  |  |
| CommonGovernment_Normalized/doc1 | AwardType | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3079 | 115 | 3194 | 1 | 1.5 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Bureau | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3064 | 279 | 3343 | 1 | 2.64 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | FundingDepartment | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3063 | 242 | 3305 | 1 | 2.38 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | FundingAgency | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3151 | 216 | 3367 | 1 | 2.19 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Category | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5968 | 202 | 6170 | 2 | 2.95 | 2 | 2 |
| CommonGovernment_Normalized/doc1 | ProductServiceCode | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6519 | 357 | 6876 | 2 | 3.82 | 2 | 2 |
| CommonGovernment_Normalized/doc1 | Naics | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2985 | 215 | 3200 | 1 | 2.19 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | ReferencedIDV | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3116 | 292 | 3408 | 1 | 2.74 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Contract | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 99.39 | 99.39 | 99.39 | 9912 | 2378 | 12290 | 2 | 20.53 | 1 | 1 |
| CommonGovernment_Normalized/doc1 | __ALL__ | True | warm | 22 | 22 | 100.0 | 100.0 | 100.0 | 99.55 | 99.55 | 99.55 | 40857 | 4296 | 45153 | 12 | 40.96 | 5 | 5 |
| CommonGovernment_Normalized/doc2 | AwardType | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2819 | 150 | 2969 | 1 | 1.69 |  |  |
| CommonGovernment_Normalized/doc2 | Bureau | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2804 | 193 | 2997 | 1 | 1.95 |  |  |
| CommonGovernment_Normalized/doc2 | FundingDepartment | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2803 | 184 | 2987 | 1 | 1.89 |  |  |
| CommonGovernment_Normalized/doc2 | FundingAgency | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2891 | 298 | 3189 | 1 | 2.74 |  |  |
| CommonGovernment_Normalized/doc2 | Category | True | cold | 3 | 2 | 100.0 | 66.67 | 80.0 | 100.0 | 66.67 | 80.0 | 2718 | 226 | 2944 | 1 | 2.18 |  |  |
| CommonGovernment_Normalized/doc2 | ProductServiceCode | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3040 | 360 | 3400 | 1 | 3.22 |  |  |
| CommonGovernment_Normalized/doc2 | Naics | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2725 | 169 | 2894 | 1 | 1.78 |  |  |
| CommonGovernment_Normalized/doc2 | ReferencedIDV | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2856 | 301 | 3157 | 1 | 2.74 |  |  |
| CommonGovernment_Normalized/doc2 | Contract | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 97.56 | 97.56 | 97.56 | 5770 | 1716 | 7486 | 1 | 14.52 |  |  |
| CommonGovernment_Normalized/doc2 | __ALL__ | True | cold | 20 | 19 | 100.0 | 95.0 | 97.44 | 98.31 | 97.22 | 97.77 | 28426 | 3597 | 32023 | 9 | 32.69 |  |  |
| CommonGovernment_Normalized/doc2 | AwardType | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2819 | 150 | 2969 | 1 | 1.69 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Bureau | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2804 | 193 | 2997 | 1 | 1.95 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | FundingDepartment | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2803 | 184 | 2987 | 1 | 1.89 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | FundingAgency | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2891 | 298 | 3189 | 1 | 2.74 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Category | True | warm | 3 | 2 | 100.0 | 66.67 | 80.0 | 100.0 | 66.67 | 80.0 | 5454 | 328 | 5782 | 2 | 3.73 | 2 | 2 |
| CommonGovernment_Normalized/doc2 | ProductServiceCode | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6163 | 526 | 6689 | 2 | 5.0 | 3 | 3 |
| CommonGovernment_Normalized/doc2 | Naics | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2725 | 169 | 2894 | 1 | 1.78 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | ReferencedIDV | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2856 | 301 | 3157 | 1 | 2.74 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Contract | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 97.56 | 97.56 | 97.56 | 9658 | 1877 | 11535 | 2 | 16.39 | 3 | 3 |
| CommonGovernment_Normalized/doc2 | __ALL__ | True | warm | 20 | 19 | 100.0 | 95.0 | 97.44 | 98.31 | 97.22 | 97.77 | 38173 | 4026 | 42199 | 12 | 37.9 | 8 | 8 |
| CommonGovernment_Normalized/d3_sem_instancias | AwardType | True | cold | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1393 | 242 | 1635 | 1 | 2.13 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Bureau | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1378 | 120 | 1498 | 1 | 1.14 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | FundingDepartment | True | cold | 0 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1377 | 313 | 1690 | 1 | 2.5 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | FundingAgency | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1465 | 157 | 1622 | 1 | 1.41 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Category | True | cold | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1292 | 264 | 1556 | 1 | 2.14 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | ProductServiceCode | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1614 | 98 | 1712 | 1 | 1.0 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Naics | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1299 | 93 | 1392 | 1 | 0.93 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | ReferencedIDV | True | cold | 0 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1430 | 281 | 1711 | 1 | 2.27 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Contract | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4344 | 114 | 4458 | 1 | 1.54 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | __ALL__ | True | cold | 0 | 9 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 15592 | 1682 | 17274 | 9 | 15.08 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | AwardType | True | warm | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1393 | 242 | 1635 | 1 | 2.13 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Bureau | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1378 | 120 | 1498 | 1 | 1.14 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | FundingDepartment | True | warm | 0 | 4 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1377 | 313 | 1690 | 1 | 2.5 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | FundingAgency | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1465 | 157 | 1622 | 1 | 1.41 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Category | True | warm | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1292 | 264 | 1556 | 1 | 2.14 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | ProductServiceCode | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1614 | 98 | 1712 | 1 | 1.0 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Naics | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1299 | 93 | 1392 | 1 | 0.93 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | ReferencedIDV | True | warm | 0 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1430 | 281 | 1711 | 1 | 2.27 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Contract | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4344 | 114 | 4458 | 1 | 1.54 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | __ALL__ | True | warm | 0 | 9 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 15592 | 1682 | 17274 | 9 | 15.08 | 0 | 0 |
| Medicare1_Normalized/doc1 | Provider | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2338 | 140 | 2478 | 1 | 1.57 |  |  |
| Medicare1_Normalized/doc1 | Prescription | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 96.67 | 96.67 | 96.67 | 8105 | 2324 | 10429 | 2 | 19.05 |  |  |
| Medicare1_Normalized/doc1 | __ALL__ | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 97.01 | 97.01 | 97.01 | 10443 | 2464 | 12907 | 3 | 20.62 |  |  |
| Medicare1_Normalized/doc1 | Provider | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2338 | 140 | 2478 | 1 | 1.57 | 0 | 0 |
| Medicare1_Normalized/doc1 | Prescription | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 88.33 | 88.33 | 88.33 | 11119 | 2572 | 13691 | 3 | 21.6 | 5 | 5 |
| Medicare1_Normalized/doc1 | __ALL__ | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 89.55 | 89.55 | 89.55 | 13457 | 2712 | 16169 | 4 | 23.17 | 5 | 5 |
| Medicare1_Normalized/doc2 | Provider | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2630 | 421 | 3051 | 1 | 3.57 |  |  |
| Medicare1_Normalized/doc2 | Prescription | True | cold | 5 | 5 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4168 | 1939 | 6107 | 1 | 15.63 |  |  |
| Medicare1_Normalized/doc2 | __ALL__ | True | cold | 9 | 9 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6798 | 2360 | 9158 | 2 | 19.2 |  |  |
| Medicare1_Normalized/doc2 | Provider | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2630 | 421 | 3051 | 1 | 3.57 | 0 | 0 |
| Medicare1_Normalized/doc2 | Prescription | True | warm | 5 | 5 | 100.0 | 100.0 | 100.0 | 97.0 | 97.0 | 97.0 | 7480 | 2197 | 9677 | 2 | 18.32 | 5 | 5 |
| Medicare1_Normalized/doc2 | __ALL__ | True | warm | 9 | 9 | 100.0 | 100.0 | 100.0 | 97.66 | 97.66 | 97.66 | 10110 | 2618 | 12728 | 3 | 21.89 | 5 | 5 |
