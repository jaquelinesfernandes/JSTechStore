---
name: engenharia-arquitetura-dados
description: Use ao criar ou alterar camadas Bronze/Silver/Gold, modelos dbt, dimensões e fatos, cargas incrementais, watermarks ou reconciliação do JSTechStore. Cobre convenções do Medallion (Parquet + DuckDB) e regras de negócio da Silver.
---

# Engenharia e Arquitetura de Dados — JSTechStore

Fluxo: PostgreSQL local (Docker, porta 5433) → Bronze (Parquet) → Silver (dbt) → Gold (DuckDB, schema `main_gold.*`) → `export_gold_parquet.py` → Power BI.

## Antes de mexer
- Ler `CLAUDE.md` (convenções de camadas) e `docs/PRD_JSTechStore_Brasil_DataEngineering.md`.
- dbt não lê `.env`: setar `DUCKDB_PATH` e `BRONZE_PATH` como variáveis de sistema antes de rodar.
- Scripts externos usam nome qualificado `main_gold.<tabela>`.

## Regras
- **Bronze:** cópia fiel, sem transformação, particionada por `_ingested_at`; PII pseudonimizada antes de gravar; watermark em `data/bronze/.watermarks/<schema>__<tabela>.json`.
- **Silver:** `stg_<schema>__<tabela>` e `int_<dominio>__<entidade>`; `materialized='incremental'` com `unique_key` natural; deduplicar por chave natural; SCD2 em `dim_cliente`, `dim_produto`, `dim_vendedor` (`valid_from`/`valid_to`/`fl_current`).
- **Gold:** dimensões `dim_*`, fatos `fato_*`, chaves `sk_*`, `*_nk`, `*_dg`; fatos incrementais com filtro em `sk_tempo`; preço fica no fato, não na dimensão.
- Regras de negócio (status do pedido, OTD, LTV, margem, desconto, RFM) estão em `CLAUDE.md`; não reinventar.
- Sempre `union_by_name=true` ao ler Parquet com schema que evolui.

## Checklist de entrega
1. `dbt run --select <modelo>` e `dbt test --select <modelo>`.
2. Testes em `schema.yml` (`not_null`, `unique`, `relationships`, `accepted_values`).
3. Reconciliar com `python quality/reconciliation/reconcile_gold_vs_source.py --table <fato>` (tolerância ≤ 0,1%).
4. Conferir tamanho do Gold exportado para o Power BI (limite 1 GB; `fato_cliente_interacao` fica fora do export).
