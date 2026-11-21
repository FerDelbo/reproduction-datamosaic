#!/usr/bin/env python3
"""Teste rápido do Qwen antes de rodar o experimento (usa a MESMA configuração do extrator).

Verifica, em ordem:
  1. QWEN_URL / QWEN_KEY resolvidos a partir do llm/.env (ou do shell);
  2. o servidor responde e o modelo existe (GET /v1/models);
  3. uma chamada curta via ChatOpenAI, igual à do entity_extractor;
  4. CONTEXTO: envia ~N tokens com uma palavra-código no INÍCIO e pede a palavra de volta.
     O Ollama trunca o começo do prompt em silêncio quando o num_ctx é pequeno; se a palavra
     não voltar, o experimento perderia o início dos documentos.

Uso:  python scripts/check_qwen.py --model qwen2.5-32b-32k [--context-tokens 30000]
"""
import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from langchain_openai import ChatOpenAI  # noqa: E402

from llm.utils import get_llm_extra_body, get_llm_request_timeout  # noqa: E402
from modules.agents.extractor.base import BaseExtractor  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--context-tokens", type=int, default=30000,
                    help="Tamanho aproximado do teste de contexto (0 = pula)")
    a = ap.parse_args()

    if "qwen" not in a.model.lower():
        sys.exit(f"ERRO: o nome do modelo precisa conter 'qwen' para usar QWEN_URL/QWEN_KEY ({a.model!r}).")

    cfg = BaseExtractor(enable_eae=True)._get_model_api_config(a.model)
    base, key = cfg["api_base"], cfg["api_key"]
    print(f"[1] QWEN_URL={base!r}  QWEN_KEY={'OK' if key else 'VAZIO'}  timeout={get_llm_request_timeout()}s")
    if not base or not key:
        sys.exit("ERRO: defina QWEN_URL e QWEN_KEY no llm/.env")

    try:
        req = urllib.request.Request(base.rstrip("/") + "/models", headers={"Authorization": f"Bearer {key}"})
        models = [m["id"] for m in json.load(urllib.request.urlopen(req, timeout=15)).get("data", [])]
    except Exception as e:
        sys.exit(f"ERRO: servidor não respondeu em {base}/models: {e}")
    print(f"[2] modelos no servidor: {models}")
    if a.model not in models:
        sys.exit(f"ERRO: {a.model!r} não está no servidor (rode ollama create/pull).")

    kw = {"model": a.model, "temperature": 0, "timeout": get_llm_request_timeout(),
          "base_url": base, "api_key": key}
    if get_llm_extra_body(a.model):
        kw["extra_body"] = get_llm_extra_body(a.model)
    llm = ChatOpenAI(**kw)

    t = time.time()
    r = llm.invoke('Return exactly this JSON and nothing else: {"ok": true}')
    print(f"[3] resposta curta em {time.time() - t:.1f}s: {r.content.strip()[:120]!r}")
    if "<think>" in r.content:
        print("    AVISO: o modelo está devolvendo <think>...; use um Qwen sem modo thinking (ex.: qwen2.5).")

    if a.context_tokens > 0:
        filler = "The quarterly procurement ledger was reconciled without exceptions. " * (a.context_tokens // 10)
        prompt = ("The code word is PELICAN-7342. Remember it.\n\n" + filler +
                  "\n\nWhat was the code word given at the very beginning? Answer with the code word only.")
        t = time.time()
        r = llm.invoke(prompt)
        used = (r.usage_metadata or {}).get("input_tokens")
        ok = "PELICAN-7342" in r.content
        print(f"[4] contexto ~{a.context_tokens} tokens (servidor contou {used}) em {time.time() - t:.1f}s: "
              f"{'OK' if ok else 'FALHOU'} -> {r.content.strip()[:80]!r}")
        if not ok:
            sys.exit("ERRO: o início do prompt foi perdido. Aumente o num_ctx (scripts/ollama/Modelfile.qwen) "
                     "ou OLLAMA_CONTEXT_LENGTH no serviço do Ollama.")
    print("Tudo certo para rodar o experimento.")


if __name__ == "__main__":
    main()
