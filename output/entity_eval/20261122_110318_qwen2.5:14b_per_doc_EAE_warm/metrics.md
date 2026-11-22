| case | table | eae | start | expected_rows | extracted_rows | row_precision | row_recall | row_f1 | cell_precision | cell_recall | cell_f1 | input_tokens | output_tokens | total_tokens | llm_calls | time_s | violations_found | violations_sent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CommonGovernment/doc1 | CommonGovernment | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 98.25 | 98.25 | 98.25 | 7016 | 3153 | 10169 | 1 | 28.09 |  |  |
| CommonGovernment/doc1 | CommonGovernment | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 98.25 | 98.25 | 98.25 | 7016 | 3153 | 10169 | 1 | 28.09 | 37 | 0 |
| CommonGovernment/doc2 | CommonGovernment | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6756 | 2351 | 9107 | 1 | 20.07 |  |  |
| CommonGovernment/doc2 | CommonGovernment | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6756 | 2351 | 9107 | 1 | 20.07 | 25 | 0 |
| CommonGovernment/d3_sem_instancias | CommonGovernment | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5330 | 127 | 5457 | 1 | 2.13 |  |  |
| CommonGovernment/d3_sem_instancias | CommonGovernment | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 5330 | 127 | 5457 | 1 | 2.13 | 0 | 0 |
| Corporations_1/doc1 | Corporations | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4705 | 496 | 5201 | 1 | 4.7 |  |  |
| Corporations_1/doc1 | Corporations | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4705 | 496 | 5201 | 1 | 4.7 | 1 | 0 |
| Corporations_1/doc2 | Corporations | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 81.48 | 81.48 | 81.48 | 4483 | 866 | 5349 | 1 | 7.41 |  |  |
| Corporations_1/doc2 | Corporations | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 81.48 | 81.48 | 81.48 | 4483 | 866 | 5349 | 1 | 7.41 | 3 | 0 |
| Medicare1/doc1 | Medicare1 | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 87.18 | 87.18 | 87.18 | 9151 | 2744 | 11895 | 2 | 22.87 |  |  |
| Medicare1/doc1 | Medicare1 | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 87.18 | 87.18 | 87.18 | 9151 | 2744 | 11895 | 2 | 22.87 | 12 | 0 |
| Medicare1/doc2 | Medicare1 | True | cold | 5 | 5 | 100.0 | 100.0 | 100.0 | 95.38 | 95.38 | 95.38 | 4669 | 2352 | 7021 | 1 | 19.27 |  |  |
| Medicare1/doc2 | Medicare1 | True | warm | 5 | 5 | 100.0 | 100.0 | 100.0 | 95.38 | 95.38 | 95.38 | 4669 | 2352 | 7021 | 1 | 19.27 | 21 | 0 |
| CommonGovernment_Normalized/doc1 | AwardType | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3079 | 124 | 3203 | 1 | 1.73 |  |  |
| CommonGovernment_Normalized/doc1 | Bureau | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3064 | 151 | 3215 | 1 | 1.69 |  |  |
| CommonGovernment_Normalized/doc1 | FundingDepartment | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3063 | 242 | 3305 | 1 | 2.36 |  |  |
| CommonGovernment_Normalized/doc1 | FundingAgency | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3151 | 216 | 3367 | 1 | 2.2 |  |  |
| CommonGovernment_Normalized/doc1 | Category | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2978 | 99 | 3077 | 1 | 1.29 |  |  |
| CommonGovernment_Normalized/doc1 | ProductServiceCode | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3300 | 287 | 3587 | 1 | 2.76 |  |  |
| CommonGovernment_Normalized/doc1 | Naics | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2985 | 230 | 3215 | 1 | 2.3 |  |  |
| CommonGovernment_Normalized/doc1 | ReferencedIDV | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3116 | 292 | 3408 | 1 | 2.75 |  |  |
| CommonGovernment_Normalized/doc1 | Contract | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6030 | 2314 | 8344 | 1 | 19.48 |  |  |
| CommonGovernment_Normalized/doc1 | __ALL__ | True | cold | 22 | 22 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 30766 | 3955 | 34721 | 9 | 36.57 |  |  |
| CommonGovernment_Normalized/doc1 | AwardType | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3079 | 124 | 3203 | 1 | 1.73 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Bureau | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3064 | 151 | 3215 | 1 | 1.69 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | FundingDepartment | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3063 | 242 | 3305 | 1 | 2.36 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | FundingAgency | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3151 | 216 | 3367 | 1 | 2.2 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Category | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2978 | 99 | 3077 | 1 | 1.29 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | ProductServiceCode | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3300 | 287 | 3587 | 1 | 2.76 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Naics | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2985 | 230 | 3215 | 1 | 2.3 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | ReferencedIDV | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3116 | 292 | 3408 | 1 | 2.75 | 0 | 0 |
| CommonGovernment_Normalized/doc1 | Contract | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6030 | 2314 | 8344 | 1 | 19.48 | 37 | 0 |
| CommonGovernment_Normalized/doc1 | __ALL__ | True | warm | 22 | 22 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 30766 | 3955 | 34721 | 9 | 36.57 | 37 | 0 |
| CommonGovernment_Normalized/doc2 | AwardType | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2819 | 150 | 2969 | 1 | 1.94 |  |  |
| CommonGovernment_Normalized/doc2 | Bureau | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2804 | 193 | 2997 | 1 | 1.95 |  |  |
| CommonGovernment_Normalized/doc2 | FundingDepartment | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2803 | 195 | 2998 | 1 | 1.96 |  |  |
| CommonGovernment_Normalized/doc2 | FundingAgency | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2891 | 270 | 3161 | 1 | 2.51 |  |  |
| CommonGovernment_Normalized/doc2 | Category | True | cold | 3 | 2 | 100.0 | 66.67 | 80.0 | 100.0 | 66.67 | 80.0 | 2718 | 160 | 2878 | 1 | 1.69 |  |  |
| CommonGovernment_Normalized/doc2 | ProductServiceCode | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3040 | 360 | 3400 | 1 | 3.23 |  |  |
| CommonGovernment_Normalized/doc2 | Naics | True | cold | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2725 | 169 | 2894 | 1 | 1.78 |  |  |
| CommonGovernment_Normalized/doc2 | ReferencedIDV | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2856 | 304 | 3160 | 1 | 2.78 |  |  |
| CommonGovernment_Normalized/doc2 | Contract | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 97.56 | 97.56 | 97.56 | 5770 | 1715 | 7485 | 1 | 14.48 |  |  |
| CommonGovernment_Normalized/doc2 | __ALL__ | True | cold | 20 | 19 | 100.0 | 95.0 | 97.44 | 98.31 | 97.22 | 97.77 | 28426 | 3516 | 31942 | 9 | 32.32 |  |  |
| CommonGovernment_Normalized/doc2 | AwardType | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2819 | 150 | 2969 | 1 | 1.94 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Bureau | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2804 | 193 | 2997 | 1 | 1.95 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | FundingDepartment | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2803 | 195 | 2998 | 1 | 1.96 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | FundingAgency | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2891 | 270 | 3161 | 1 | 2.51 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Category | True | warm | 3 | 2 | 100.0 | 66.67 | 80.0 | 100.0 | 66.67 | 80.0 | 2718 | 160 | 2878 | 1 | 1.69 | 2 | 0 |
| CommonGovernment_Normalized/doc2 | ProductServiceCode | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 3040 | 360 | 3400 | 1 | 3.23 | 3 | 0 |
| CommonGovernment_Normalized/doc2 | Naics | True | warm | 2 | 2 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2725 | 169 | 2894 | 1 | 1.78 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | ReferencedIDV | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2856 | 304 | 3160 | 1 | 2.78 | 0 | 0 |
| CommonGovernment_Normalized/doc2 | Contract | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 97.56 | 97.56 | 97.56 | 5770 | 1715 | 7485 | 1 | 14.48 | 27 | 0 |
| CommonGovernment_Normalized/doc2 | __ALL__ | True | warm | 20 | 19 | 100.0 | 95.0 | 97.44 | 98.31 | 97.22 | 97.77 | 28426 | 3516 | 31942 | 9 | 32.32 | 32 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | AwardType | True | cold | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1393 | 242 | 1635 | 1 | 2.32 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Bureau | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1378 | 124 | 1502 | 1 | 1.16 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | FundingDepartment | True | cold | 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1377 | 269 | 1646 | 1 | 2.18 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | FundingAgency | True | cold | 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1465 | 359 | 1824 | 1 | 2.86 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Category | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1292 | 147 | 1439 | 1 | 1.31 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | ProductServiceCode | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1614 | 95 | 1709 | 1 | 0.96 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Naics | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1299 | 105 | 1404 | 1 | 1.01 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | ReferencedIDV | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1430 | 128 | 1558 | 1 | 1.17 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | Contract | True | cold | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4344 | 131 | 4475 | 1 | 1.67 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | __ALL__ | True | cold | 0 | 8 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 15592 | 1600 | 17192 | 9 | 14.66 |  |  |
| CommonGovernment_Normalized/d3_sem_instancias | AwardType | True | warm | 0 | 2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1393 | 242 | 1635 | 1 | 2.32 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Bureau | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1378 | 124 | 1502 | 1 | 1.16 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | FundingDepartment | True | warm | 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1377 | 269 | 1646 | 1 | 2.18 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | FundingAgency | True | warm | 0 | 3 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 1465 | 359 | 1824 | 1 | 2.86 | 3 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Category | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1292 | 147 | 1439 | 1 | 1.31 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | ProductServiceCode | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1614 | 95 | 1709 | 1 | 0.96 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Naics | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1299 | 105 | 1404 | 1 | 1.01 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | ReferencedIDV | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 1430 | 128 | 1558 | 1 | 1.17 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | Contract | True | warm | 0 | 0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4344 | 131 | 4475 | 1 | 1.67 | 0 | 0 |
| CommonGovernment_Normalized/d3_sem_instancias | __ALL__ | True | warm | 0 | 8 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 15592 | 1600 | 17192 | 9 | 14.66 | 3 | 0 |
| Medicare1_Normalized/doc1 | Provider | True | cold | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2338 | 140 | 2478 | 1 | 1.57 |  |  |
| Medicare1_Normalized/doc1 | Prescription | True | cold | 3 | 3 | 100.0 | 100.0 | 100.0 | 90.0 | 90.0 | 90.0 | 7942 | 2354 | 10296 | 2 | 19.33 |  |  |
| Medicare1_Normalized/doc1 | __ALL__ | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 91.04 | 91.04 | 91.04 | 10280 | 2494 | 12774 | 3 | 20.9 |  |  |
| Medicare1_Normalized/doc1 | Provider | True | warm | 1 | 1 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2338 | 140 | 2478 | 1 | 1.57 | 0 | 0 |
| Medicare1_Normalized/doc1 | Prescription | True | warm | 3 | 3 | 100.0 | 100.0 | 100.0 | 90.0 | 90.0 | 90.0 | 7942 | 2354 | 10296 | 2 | 19.33 | 12 | 0 |
| Medicare1_Normalized/doc1 | __ALL__ | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 91.04 | 91.04 | 91.04 | 10280 | 2494 | 12774 | 3 | 20.9 | 12 | 0 |
| Medicare1_Normalized/doc2 | Provider | True | cold | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2630 | 421 | 3051 | 1 | 3.68 |  |  |
| Medicare1_Normalized/doc2 | Prescription | True | cold | 5 | 5 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4168 | 1939 | 6107 | 1 | 15.57 |  |  |
| Medicare1_Normalized/doc2 | __ALL__ | True | cold | 9 | 9 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6798 | 2360 | 9158 | 2 | 19.25 |  |  |
| Medicare1_Normalized/doc2 | Provider | True | warm | 4 | 4 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 2630 | 421 | 3051 | 1 | 3.68 | 0 | 0 |
| Medicare1_Normalized/doc2 | Prescription | True | warm | 5 | 5 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 4168 | 1939 | 6107 | 1 | 15.57 | 21 | 0 |
| Medicare1_Normalized/doc2 | __ALL__ | True | warm | 9 | 9 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 6798 | 2360 | 9158 | 2 | 19.25 | 21 | 0 |
