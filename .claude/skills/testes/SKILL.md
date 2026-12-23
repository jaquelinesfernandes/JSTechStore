---
name: testes
description: Use para escrever, rodar ou revisar testes do JSTechStore: pytest (ingestão, LGPD, geradores), testes dbt (schema.yml) e reconciliação Gold vs. fonte.
---

# Testes — JSTechStore

| Tipo | Onde | Comando |
|---|---|---|
| Unitários Python | `tests/` | `pytest tests/ -v` |
| dbt (schema) | `schema.yml` por modelo | `dbt test` / `dbt test --select gold` |
| Reconciliação | `quality/reconciliation/` | `python quality/reconciliation/reconcile_gold_vs_source.py --table fato_venda` |
| LGPD | dry-run da exclusão | `python quality/lgpd/exclusao_titular.py --cpf_hash <hash> --dry-run` |

## Regras
- Conector: testar com respostas de banco mockadas, sem rede.
- Pseudonimização: testar determinismo (mesma entrada, mesmo hash) e ausência de PII no resultado.
- Todo modelo novo precisa de `not_null` e `unique` na chave, `relationships` nas FKs e `accepted_values` nos enums.
- Reconciliação com tolerância ≤ 0,1%.
- Bug corrigido deve ganhar teste que falharia antes da correção.
- Rodar `ruff check .`, `ruff format --check .` e `pytest` antes de abrir PR.
