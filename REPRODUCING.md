# Reproduzindo os resultados deste repositório
 
Este arquivo complementa o `README.md` (que descreve o DataMosaic original: arquitetura,
backend/frontend, API). Aqui está o que foi **executado e medido neste repositório** e,
no final, o **passo a passo para reproduzir** esses resultados.
 
> **Escopo:** esta avaliação aplica o extrator de entidades do DataMosaic a dados de outro benchmark
> (Public BI Benchmark). Trata-se de uma **extensão** do método a novos dados, e não da replicação
> direta dos experimentos do artigo original.
 
> **Importante:** o `results.md` da raiz é a tabela do artigo original (upstream, `HKUSTDial/DataMosaic`),
> não os resultados desta reprodução. Os resultados desta reprodução estão em `output/entity_eval/`.
 
---
 
## 1. O que esta reprodução avalia
 
Em vez de rodar o pipeline completo (`test_dataset_evaluate.py`), a reprodução isola a etapa de
**Entity Extraction** do DataMosaic (`modules/agents/extractor/entity_extractor.py`) e compara a saída
com um gabarito (`answer*.json`).
 
| Item | Onde está |
|---|---|
| Script de avaliação (cold start e, opcionalmente, warm start) | `evaluate_entity_extraction.py` |
| Casos de teste (12 casos) | `eval_cases.json` |
| Dados: `CommonGovernment`, `Corporations_1`, `medicare1` (schema flat e normalizado em 3FN) | `dataset/` |
| Geração dos gabaritos e schemas | `scripts/build_commongov_case.py`, `scripts/build_medicare_case.py`, `scripts/normalized_schemas.py` |
| Consolidação de resultados | `scripts/summarize_results.py` |
| Teste do Qwen local (inclui teste de truncamento de contexto) | `scripts/check_qwen.py`, `scripts/ollama/Modelfile.qwen` |
| Teste isolado dos detectores MCP (opcional) | `run_detector.py` |
| Dependências validadas para o experimento | `requirements-experiment.txt` |
| Resultados já gerados | `output/entity_eval/` |
 
### Variações avaliadas
 
- **EAE** (dica "scan entities first" no prompt) ligado vs. desligado (`--no-eae`).
- **Cold start** (extração inicial) vs. **warm start** (`--warm-start`: roda detectores MCP e reextrai células com violação).
- **Ablação `--warm-fill-missing`**: cria células vazias para campos omitidos, para que também sejam reextraídos.
- **Modelos:** `gpt-4o-mini` (API OpenAI) e `qwen2.5:14b` (Ollama local).
 
### Métricas
 
`cell_precision/recall/f1` (mesma lógica de `test_dataset_evaluate.py`), `row_precision/recall/f1`
(linha casada com similaridade ≥ 0,5), tokens de entrada/saída, número de chamadas e tempo.
Em casos sem instâncias esperadas (`d3_sem_instancias`), 0 linhas esperadas e 0 extraídas contam como 100.
 
---

## 2. Passo a passo para reproduzir
 
> Os passos abaixo foram verificados da seguinte forma: instalação das dependências fixadas no Python 3.12.3,
> `--list` (offline), `scripts/summarize_results.py` sobre os resultados versionados e regeneração dos gabaritos
> (sem diferença em relação aos arquivos versionados). As chamadas reais ao LLM (passos 6 e 7) usam
> exatamente os parâmetros do script e os nomes das pastas de resultado, mas dependem da sua chave de API
> e do seu Ollama.
 
### Pré-requisitos
 
- Linux ou macOS (ou WSL). Os nomes das pastas de resultado do Qwen contêm `:` (`qwen2.5:14b`), inválido no Windows.
- Python **3.12** (versão em que `requirements-experiment.txt` foi testado).
- Git.
- Para `gpt-4o-mini`: chave de API OpenAI.
- Para `qwen2.5:14b`: [Ollama](https://ollama.com) instalado e espaço/memória suficientes para o modelo de 14B.
 
### Passo 1 — Clonar o repositório
 
```bash
git clone https://github.com/FerDelbo/reproduction-datamosaic.git
cd reproduction-datamosaic
```
 
### Passo 2 — Criar o ambiente e instalar as dependências
 
Use `requirements-experiment.txt`. O `requirements.txt` original fixa `langchain==0.3.0`, que é incompatível
com `langchain-classic>=1.0` e não inclui pacotes importados pelo extrator (`langchain-openai`,
`langchain-google-genai`, `tiktoken`, `requests`).
 
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-experiment.txt
```
 
### Passo 3 — Configurar `llm/.env`
 
```bash
cp llm/.env.example llm/.env
```
 
Edite `llm/.env`. Para reproduzir os dois conjuntos de resultados:
 
```env
# gpt-4o-mini (qualquer modelo sem "qwen"/"deepseek" no nome usa estas duas variáveis)
API_KEY=sk-...sua-chave...
API_URL=https://api.openai.com/v1
 
# qwen2.5:14b via Ollama (qualquer modelo com "qwen" no nome usa estas duas variáveis)
QWEN_KEY=ollama
QWEN_URL=http://localhost:11434/v1
 
LLM_REQUEST_TIMEOUT=900
LLM_MAX_RETRIES=3
LLM_RETRY_DELAY=3
```
 
O arquivo `llm/.env` está no `.gitignore`; não o versione.
 
### Passo 4 — (Qwen) Preparar o Ollama e testar
 
```bash
ollama pull qwen2.5:14b
python scripts/check_qwen.py --model qwen2.5:14b
```
 
O `check_qwen.py` confere se o servidor responde, se o modelo existe e se o **contexto não está sendo truncado**.
O Ollama trunca o início do prompt em silêncio quando o `num_ctx` é pequeno, e os prompts deste experimento
chegam a ~9 mil tokens por chamada nos casos flat.
 
Se o teste de contexto falhar, aumente o contexto do servidor. O repositório traz um exemplo em
`scripts/ollama/Modelfile.qwen` (feito para o 32B). Para o 14B, copie-o trocando o `FROM`:
 
```
FROM qwen2.5:14b
PARAMETER num_ctx 32768
PARAMETER temperature 0
```
 
```bash
ollama create qwen2.5-14b-32k -f scripts/ollama/Modelfile.qwen
python scripts/check_qwen.py --model qwen2.5-14b-32k
```
 
Os resultados versionados usam o nome `qwen2.5:14b`. Se usar o alias, as pastas de saída terão o nome do alias.
 
### Passo 5 — Conferir os casos e a estimativa de custo (não chama a API)
 
```bash
python evaluate_entity_extraction.py --config eval_cases.json --list
```
 
Mostra os 12 casos com a estimativa de tokens de entrada da primeira chamada (cerca de 114 mil no total,
sem contar saída nem retries). Para limitar o gasto, use `--budget <tokens>` ou `--confirm` nos passos seguintes.
 
> Os comandos abaixo gravam em `output/repro/` (via `--output-dir`) para não misturar com os resultados
> versionados, já que `metrics.csv` é **acumulativo**.
 
### Passo 6 — Reproduzir os resultados do `gpt-4o-mini`
 
Casos de `CommonGovernment` (flat e normalizado), com EAE e sem EAE, sem warm start:
 
```bash
# EAE
python evaluate_entity_extraction.py --config eval_cases.json --model gpt-4o-mini \
    --case 'CommonGovernment/*' 'CommonGovernment_Normalized/*' \
    --output-dir output/repro
 
# noEAE
python evaluate_entity_extraction.py --config eval_cases.json --model gpt-4o-mini \
    --case 'CommonGovernment/*' 'CommonGovernment_Normalized/*' \
    --no-eae --output-dir output/repro
```
 
Os resultados versionados foram gerados com um caso por execução; rodar vários casos de uma vez produz
as mesmas métricas por caso.
 
### Passo 7 — Reproduzir os resultados do `qwen2.5:14b` (A, B e C)
 
Todos os 12 casos de `eval_cases.json`, em três configurações:
 
```bash
# A — EAE + warm start (detectores padrão: type,value,structure,format,temporal,reference)
python evaluate_entity_extraction.py --config eval_cases.json --model qwen2.5:14b \
    --warm-start --output-dir output/repro
 
# B — noEAE + warm start
python evaluate_entity_extraction.py --config eval_cases.json --model qwen2.5:14b \
    --warm-start --no-eae --output-dir output/repro
 
# C — EAE + warm start + ablação warm-fill-missing
python evaluate_entity_extraction.py --config eval_cases.json --model qwen2.5:14b \
    --warm-start --warm-fill-missing --detectors value,structure,temporal,reference \
    --output-dir output/repro
```
 
Cada execução levou cerca de 5 a 6 minutos na máquina do experimento (conforme os timestamps de
`output/log_A_eae.txt`, `log_B_noeae.txt` e `log_C_ablacao.txt`). Para guardar o log, use
`... 2>&1 | tee output/repro/log_A.txt`.
 
Cada execução cria `output/repro/<timestamp>_<modelo>_per_doc_<EAE|noEAE>[_warm|_warmfill]/` com
`metrics.md`, `predictions.json`, `comparisons.json` (e `violations.json` / `predictions_warm.json` no warm start).
 
### Passo 8 — Consolidar e comparar com os resultados versionados
 
```bash
# Tabela consolidada dos SEUS resultados (substitua pelos nomes reais das pastas geradas)
python scripts/summarize_results.py \
    "output/repro/<pasta_A_EAE_warm>" \
    "output/repro/<pasta_B_noEAE_warm>" \
    "output/repro/<pasta_C_EAE_warmfill>" \
    --out output/repro/resultados.md
 
# Tabela consolidada dos resultados versionados, para comparar
python scripts/summarize_results.py \
    "output/entity_eval/20261122_110318_qwen2.5:14b_per_doc_EAE_warm" \
    "output/entity_eval/20261122_110916_qwen2.5:14b_per_doc_noEAE_warm" \
    "output/entity_eval/20261122_111418_qwen2.5:14b_per_doc_EAE_warmfill"
```
 
O `summarize_results.py` mostra Row F1, tokens totais e violações encontradas/enviadas apenas para os
casos com várias tabelas (os normalizados). Para os casos flat, compare as colunas `cell_f1` e `row_f1`
dos `metrics.md` / `metrics.csv` de cada pasta.
 
### Passo 9 — (Opcional) Regenerar gabaritos e schemas
 
Não precisa dos CSVs brutos do Public BI Benchmark (8,8 GB e 1,7 GB, fora do Git): as linhas de origem
estão embutidas nos scripts.
 
```bash
python scripts/build_commongov_case.py
python scripts/build_medicare_case.py
python scripts/normalized_schemas.py
git status   # deve continuar limpo
```
 
### Passo 10 — (Opcional) Testar os detectores MCP isoladamente
 
```bash
python run_detector.py --detector all --inject 5 \
    --schema dataset/CommonGovernment/schema_commongov_normalized.json \
    --data   dataset/CommonGovernment/answer_normalized.json
```
 
Gera `output/detection/<timestamp>_<tag>/` (essa pasta está no `.gitignore`).
Os detectores `logic` e `aggregation` chamam LLM e exigem `--allow-llm`.
 
---
 
## 3. Observações e limitações para quem for reproduzir
 
- **Não espere números idênticos.** A temperatura está em 0, mas não há *seed*; o resultado depende da versão
  do modelo da API, da versão do Ollama e da quantização do `qwen2.5:14b`. Espere pequenas diferenças no cell F1.
- **Uma execução por configuração.** Os resultados versionados não têm repetições, então não há estimativa de variância.
- **`metrics.csv` acumula linhas** em qualquer `--output-dir` já existente; use um diretório novo por rodada.
- **Arquivos legados, não necessários para esta reprodução:** `extract.py` tem um caminho absoluto fixo
  (`/home/fernando/Área de Trabalho/DataMosaic/...`) e `main.py` importa `llm.agent`, que não existe em `llm/`.
  As pastas `output/extraido*_gpt-4o-mini_*.json` vêm de execuções antigas do `extract.py`.
- **Pipeline completo e interface web** (backend Flask + frontend React, `test_dataset_evaluate.py`,
  `llm_evaluate.py`, `update_experiment/`) não fazem parte dos resultados descritos aqui; para eles, siga o `README.md`.
 