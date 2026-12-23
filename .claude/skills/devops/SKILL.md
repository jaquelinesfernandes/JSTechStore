---
name: devops
description: Use para Docker, GitHub Actions, CI, orquestração do pipeline diário, secrets e execução manual do incremental do JSTechStore.
---

# DevOps — JSTechStore

## Estado atual
- `Daily Pipeline` (`.github/workflows/daily_pipeline.yml`) está **desativado** (`gh workflow disable`). Era o caminho GCP e faltam os secrets `GCP_PROJECT`, `GCP_SERVICE_ACCOUNT_KEY`, `GCS_BUCKET`; o `DATABASE_URL` do repositório aponta para o Neon antigo.
- O incremental roda manualmente em máquina local.
- CI (`ci_dbt_tests.yml`) roda em PRs: ruff lint, ruff format, pytest, dbt compile + test.

## Incremental manual
```bash
docker compose up -d
python scripts/generate_daily.py --date today
python -m ingestion.connectors.postgres.extract --mode incremental
cd transformation/dbt_project && dbt run && dbt test --select gold && cd ../..
python scripts/export_gold_parquet.py
```
Antes: `DUCKDB_PATH` e `BRONZE_PATH` como variáveis de sistema.

## Regras
- Nunca commitar `.env`, chaves `*-keyfile.json` ou service accounts (já no `.gitignore`).
- Secrets de CI ficam no environment `production`; conferir com `gh secret list --env production`.
- Reativar o workflow só depois de decidir o caminho (local/VPS ou nuvem) e ajustar secrets.
- Parar apenas containers do próprio projeto; há containers de outros projetos na mesma máquina.
