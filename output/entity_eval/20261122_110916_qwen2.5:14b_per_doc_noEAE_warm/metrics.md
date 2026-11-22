| case | table | eae | start | expected_rows | extracted_rows | row_precision | row_recall | row_f1 | cell_precision | cell_recall | cell_f1 | input_tokens | output_tokens | total_tokens | llm_calls | time_s | violations_found | violations_sent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CommonGovernment/doc1 | CommonGovernment | False | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 98.25 | 98.25 | 98.25 | 6997 | 3138 | 10135 | 1 | 26.51 |  |  |
| CommonGovernment/doc1 | CommonGovernment | False | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 98.25 | 98.25 | 98.25 | 6997 | 3138 | 10135 | 1 | 26.51 | 37 | 0 |
| CommonGovernment/doc2 | CommonGovernment | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 98.83 | 98.83 | 98.83 | 6737 | 2343 | 9080 | 1 | 19.9 |  |  |
| CommonGovernment/doc2 | CommonGovernment | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 98.83 | 98.83 | 98.83 | 6737 | 2343 | 9080 | 1 | 19.9 | 25 | 0 |
| CommonGovernment/d3_sem_instancias | CommonGovernment | False | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5311 | 134 | 5445 | 1 | 2.13 |  |  |
| CommonGovernment/d3_sem_instancias | CommonGovernment | False | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5311 | 134 | 5445 | 1 | 2.13 | 0 | 0 |
| Corporations_1/doc1 | Corporations | False | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4686 | 498 | 5184 | 1 | 4.79 |  |  |
| Corporations_1/doc1 | Corporations | False | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4686 | 498 | 5184 | 1 | 4.79 | 1 | 0 |
| Corporations_1/doc2 | Corporations | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 81.48 | 81.48 | 81.48 | 4464 | 928 | 5392 | 1 | 7.88 |  |  |
| Corporations_1/doc2 | Corporations | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 81.48 | 81.48 | 81.48 | 4464 | 928 | 5392 | 1 | 7.88 | 3 | 0 |
| Medicare1/doc1 | Medicare1 | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 89.74 | 89.74 | 89.74 | 9161 | 2774 | 11935 | 2 | 23.18 |  |  |
| Medicare1/doc1 | Medicare1 | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 89.74 | 89.74 | 89.74 | 9161 | 2774 | 11935 | 2 | 23.18 | 12 | 0 |
| Medicare1/doc2 | Medicare1 | False | cold | 5 | 5 | 100.0 | 100.0 | 100.0 | 93.08 | 93.08 | 93.08 | 4650 | 2341 | 6991 | 1 | 19.15 |  |  |
| Medicare1/doc2 | Medicare1 | False | warm | 5 | 5 | 100.0 | 100.0 | 100.0 | 93.08 | 93.08 | 93.08 | 4650 | 2341 | 6991 | 1 | 19.15 | 21 | 0 |
| CommonGovernment_Normalized/doc1 | AwardType | False | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3060 | 122 | 3182 | 1 | 1.72 |  |  |
| CommonGovernment_Normalized/doc1 | Bureau | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3045 | 151 | 3196 | 1 | 1.69 |  |  |
| CommonGovernment_Normalized/doc1 | FundingDepartment | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3044 | 242 | 3286 | 1 | 2.37 |  |  |
| CommonGovernment_Normalized/doc1 | FundingAgency | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3132 | 216 | 3348 | 1 | 2.22 |  |  |
| CommonGovernment_Normalized/doc1 | Category | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2959 | 99 | 3058 | 1 | 1.29 |  |  |
| CommonGovernment_Normalized/doc1 | ProductServiceCode | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3281 | 236 | 3517 | 1 | 2.37 |  |  |
| CommonGovernment_Normalized/doc1 | Naics | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2966 | 189 | 3155 | 1 | 1.99 |  |  |
| CommonGovernment_Normalized/doc1 | ReferencedIDV | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3097 | 279 | 3376 | 1 | 2.63 |  |  |
| CommonGovernment_Normalized/doc1 | Contract | False | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6011 | 2271 | 8282 | 1 | 19.03 |  |  |
| CommonGovernment_Normalized/doc1 | __ALL__ | False | cold | 22 | 22 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 30595 | 3805 | 34400 | 9 | 35.31 |  |  |
| CommonGovernment_Normalized/doc1 | AwardType | False | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3060 | 122 | 3182 | 1 | 1.72 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Bureau | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3045 | 151 | 3196 | 1 | 1.69 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | FundingDepartment | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3044 | 242 | 3286 | 1 | 2.37 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | FundingAgency | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3132 | 216 | 3348 | 1 | 2.22 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Category | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2959 | 99 | 3058 | 1 | 1.29 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | ProductServiceCode | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3281 | 236 | 3517 | 1 | 2.37 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Naics | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2966 | 189 | 3155 | 1 | 1.99 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | ReferencedIDV | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3097 | 279 | 3376 | 1 | 2.63 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Contract | False | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6011 | 2271 | 8282 | 1 | 19.03 | 37 | 0 |
| CommonGovernment_Normalized/doc1 | __ALL__ | False | warm | 22 | 22 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 30595 | 3805 | 34400 | 9 | 35.31 | 37 | 0 |
| CommonGovernment_Normalized/doc2 | AwardType | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2800 | 166 | 2966 | 1 | 2.05 |  |  |
| CommonGovernment_Normalized/doc2 | Bureau | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2785 | 120 | 2905 | 1 | 1.42 |  |  |
| CommonGovernment_Normalized/doc2 | FundingDepartment | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2784 | 183 | 2967 | 1 | 1.86 |  |  |
| CommonGovernment_Normalized/doc2 | FundingAgency | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2872 | 280 | 3152 | 1 | 2.59 |  |  |
| CommonGovernment_Normalized/doc2 | Category | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2699 | 133 | 2832 | 1 | 1.5 |  |  |
| CommonGovernment_Normalized/doc2 | ProductServiceCode | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3021 | 360 | 3381 | 1 | 3.24 |  |  |
| CommonGovernment_Normalized/doc2 | Naics | False | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2706 | 170 | 2876 | 1 | 1.79 |  |  |
| CommonGovernment_Normalized/doc2 | ReferencedIDV | False | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2837 | 267 | 3104 | 1 | 2.49 |  |  |
| CommonGovernment_Normalized/doc2 | Contract | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 97.56 | 97.56 | 97.56 | 5751 | 1716 | 7467 | 1 | 14.38 |  |  |
| CommonGovernment_Normalized/doc2 | __ALL__ | False | cold | 20 | 20 | 100.0 | 100.0 | 100.0 | 98.33 | 98.33 | 98.33 | 28255 | 3395 | 31650 | 9 | 31.31 |  |  |
| CommonGovernment_Normalized/doc2 | AwardType | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2800 | 166 | 2966 | 1 | 2.05 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Bureau | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2785 | 120 | 2905 | 1 | 1.42 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | FundingDepartment | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2784 | 183 | 2967 | 1 | 1.86 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | FundingAgency | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2872 | 280 | 3152 | 1 | 2.59 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Category | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2699 | 133 | 2832 | 1 | 1.5 | 3 | 0 |
| CommonGovernment_Normalized/doc2 | ProductServiceCode | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3021 | 360 | 3381 | 1 | 3.24 | 3 | 0 |
| CommonGovernment_Normalized/doc2 | Naics | False | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2706 | 170 | 2876 | 1 | 1.79 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | ReferencedIDV | False | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2837 | 267 | 3104 | 1 | 2.49 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Contract | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 97.56 | 97.56 | 97.56 | 5751 | 1716 | 7467 | 1 | 14.38 | 27 | 0 |
| CommonGovernment_Normalized/doc2 | __ALL__ | False | warm | 20 | 20 | 100.0 | 100.0 | 100.0 | 98.33 | 98.33 | 98.33 | 28255 | 3395 | 31650 | 9 | 31.31 | 33 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | AwardType | False | cold | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1374 | 256 | 1630 | 1 | 2.45 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Bureau | False | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1359 | 124 | 1483 | 1 | 1.17 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | FundingDepartment | False | cold | 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1358 | 233 | 1591 | 1 | 1.92 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | FundingAgency | False | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1446 | 123 | 1569 | 1 | 1.17 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Category | False | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1273 | 146 | 1419 | 1 | 1.29 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | ProductServiceCode | False | cold | 0 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1595 | 251 | 1846 | 1 | 2.09 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Naics | False | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1280 | 93 | 1373 | 1 | 0.94 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | ReferencedIDV | False | cold | 0 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1411 | 354 | 1765 | 1 | 2.79 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Contract | False | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4325 | 116 | 4441 | 1 | 1.56 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | __ALL__ | False | cold | 0 | 7 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 15421 | 1696 | 17117 | 9 | 15.38 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | AwardType | False | warm | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1374 | 256 | 1630 | 1 | 2.45 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Bureau | False | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1359 | 124 | 1483 | 1 | 1.17 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | FundingDepartment | False | warm | 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1358 | 233 | 1591 | 1 | 1.92 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | FundingAgency | False | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1446 | 123 | 1569 | 1 | 1.17 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Category | False | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1273 | 146 | 1419 | 1 | 1.29 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | ProductServiceCode | False | warm | 0 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1595 | 251 | 1846 | 1 | 2.09 | 1 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Naics | False | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1280 | 93 | 1373 | 1 | 0.94 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | ReferencedIDV | False | warm | 0 | 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1411 | 354 | 1765 | 1 | 2.79 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Contract | False | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4325 | 116 | 4441 | 1 | 1.56 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | __ALL__ | False | warm | 0 | 7 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 15421 | 1696 | 17117 | 9 | 15.38 | 1 | 0 |
| Medicare1_Normalized/doc1 | Provider | False | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2319 | 138 | 2457 | 1 | 1.56 |  |  |
| Medicare1_Normalized/doc1 | Prescription | False | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 95.0 | 95.0 | 95.0 | 7893 | 2323 | 10216 | 2 | 19.11 |  |  |
| Medicare1_Normalized/doc1 | __ALL__ | False | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 95.52 | 95.52 | 95.52 | 10212 | 2461 | 12673 | 3 | 20.67 |  |  |
| Medicare1_Normalized/doc1 | Provider | False | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2319 | 138 | 2457 | 1 | 1.56 | 0 | 0 |
| Medicare1_Normalized/doc1 | Prescription | False | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 95.0 | 95.0 | 95.0 | 7893 | 2323 | 10216 | 2 | 19.11 | 13 | 0 |
| Medicare1_Normalized/doc1 | __ALL__ | False | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 95.52 | 95.52 | 95.52 | 10212 | 2461 | 12673 | 3 | 20.67 | 13 | 0 |
| Medicare1_Normalized/doc2 | Provider | False | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2611 | 430 | 3041 | 1 | 3.78 |  |  |
| Medicare1_Normalized/doc2 | Prescription | False | cold | 5 | 5 | 100.0 | 100.0 | 100.0 | 99.0 | 99.0 | 99.0 | 4149 | 1938 | 6087 | 1 | 15.61 |  |  |
| Medicare1_Normalized/doc2 | __ALL__ | False | cold | 9 | 9 | 100.0 | 100.0 | 100.0 | 99.22 | 99.22 | 99.22 | 6760 | 2368 | 9128 | 2 | 19.39 |  |  |
| Medicare1_Normalized/doc2 | Provider | False | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2611 | 430 | 3041 | 1 | 3.78 | 0 | 0 |
| Medicare1_Normalized/doc2 | Prescription | False | warm | 5 | 5 | 100.0 | 100.0 | 100.0 | 99.0 | 99.0 | 99.0 | 4149 | 1938 | 6087 | 1 | 15.61 | 21 | 0 |
| Medicare1_Normalized/doc2 | __ALL__ | False | warm | 9 | 9 | 100.0 | 100.0 | 100.0 | 99.22 | 99.22 | 99.22 | 6760 | 2368 | 9128 | 2 | 19.39 | 21 | 0 |
