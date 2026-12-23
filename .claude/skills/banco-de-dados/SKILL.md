---
name: banco-de-dados
description: Use para trabalhar com o PostgreSQL de origem (schemas vendas, clientes, produtos, estoque, logistica, financeiro, marketing, rh), com o DuckDB do Gold, índices, consultas SQL e performance.
---

# Banco de Dados — JSTechStore

## PostgreSQL (fonte OLTP)
- Docker: container `jstechstore_postgres`, porta **5433** (5432 é do `nutribot_db`); `docker compose up -d`.
- Usuário, senha e banco de dev local: `jstechstore`. Nunca reaproveitar essas credenciais fora do ambiente local.
- Controle incremental por coluna `updated_at`; toda tabela de origem precisa dela.
- Schemas e tabelas-chave estão em `CLAUDE.md` (tabela "Source Schema Mapping").

## DuckDB (Gold)
- Arquivo `data/gold/jstechstore.duckdb`; tabelas em `main_gold.*`. Abrir em `read_only=True` para consultas, para não travar o dbt.
- Ler Parquet direto com `read_parquet(..., union_by_name=true)`.
- Evitar `SELECT *` em fatos grandes (`fato_venda` ~1,4 M linhas, `fato_cliente_interacao` ~25 M).

## Boas práticas SQL
- Filtrar por `sk_tempo` ou data em fatos; agregar antes de juntar com dimensões grandes.
- Valores monetários em BRL com 2 casas; datas em UTC.
