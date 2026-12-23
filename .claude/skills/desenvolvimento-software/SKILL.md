---
name: desenvolvimento-software
description: Use ao escrever ou revisar código Python do JSTechStore (ingestão, geração de dados, scripts, qualidade). Cobre estilo, ruff, tratamento de erros e estrutura.
---

# Desenvolvimento de Software — JSTechStore

- Python; conectores em `ingestion/`, scripts em `scripts/`, qualidade em `quality/`.
- **Lint e formato:** `ruff check .` e `ruff format --check .` precisam passar; o CI usa o ruff mais recente (`pip install -U ruff`), e ele também formata blocos de código em Markdown.
- Capturas amplas (`except Exception`) só quando a falha não pode derrubar o pipeline; nesse caso `# noqa: BLE001` com motivo.
- Imports no topo do arquivo; carregar `.env` com `load_dotenv()` sem quebrar a ordem de imports.
- Logs com `logging`, não `print`, em código de pipeline.
- Sem segredos no código; configuração por variáveis de ambiente (`DATABASE_URL`, `DUCKDB_PATH`, `BRONZE_PATH`, `LGPD_HMAC_SALT`).
- Commits em português, no formato `tipo(escopo): descrição`, uma mudança lógica por commit; PR para `main`.
- Rodar `pytest tests/ -q` antes de commitar.
