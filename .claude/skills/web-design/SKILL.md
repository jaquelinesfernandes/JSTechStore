---
name: web-design
description: Use quando o JSTechStore precisar de páginas web, portal de documentação, site estático ou visuais HTML (por exemplo relatórios compartilháveis fora do Power BI).
---

# Web Design — JSTechStore

O projeto hoje não tem front-end web; a entrega é Power BI. Use esta skill apenas se for criada uma página (documentação, relatório estático, portal).

- HTML/CSS semântico, responsivo (mobile primeiro), sem dependência pesada quando HTML estático resolve.
- Reaproveitar a paleta e a tipografia do [design-system](../design-system/SKILL.md).
- Acessibilidade: contraste mínimo AA, foco visível, `alt` em imagens, navegação por teclado.
- Gráficos: dados a partir de export do Gold (Parquet/CSV); nunca embutir PII ou `cpf_hash` na página.
- Nenhum segredo ou string de conexão no cliente.
- Documentação do dbt já tem site próprio: `dbt docs generate && dbt docs serve`.
