---
name: documentacao
description: Use ao criar ou atualizar documentação do JSTechStore: dicionário de dados, métricas do Power BI, decisões de arquitetura, onboarding, LGPD e PRD.
---

# Documentação — JSTechStore

## Onde fica
- `docs/PRD_JSTechStore_Brasil_DataEngineering.md` — requisitos.
- `docs/arquitetura/` — decisões e diagramas.
- `docs/dicionario_dados/` — dicionário e `metricas_powerbi.md` (medidas DAX).
- `docs/lgpd/`, `docs/onboarding/`, `docs/migração/`.

## Regras
- Escrever em português, direto, com exemplos executáveis.
- Toda medida DAX nova entra em `metricas_powerbi.md` (nome, fórmula, regra de negócio, tabela de origem).
- Toda coluna nova do Gold entra no dicionário (nome, tipo, descrição, regra).
- Decisão de arquitetura: data, contexto, decisão, consequências.
- Atualizar `CLAUDE.md` quando mudar comando, convenção ou arquitetura.
- Blocos de código em Markdown são validados pelo `ruff format` no CI: manter Python formatado.
