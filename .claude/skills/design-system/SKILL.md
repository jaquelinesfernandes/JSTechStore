---
name: design-system
description: Use para padronizar a identidade visual dos dashboards Power BI do JSTechStore: tema, paleta, tipografia, componentes de visual e nomenclatura de medidas.
---

# Design System — JSTechStore (Power BI)

- Tema do relatório em `powerbi/reports/JSTechStoreBrasil.Report/StaticResources/`; alterações visuais passam por tema, não por formatação visual a visual.
- Definir e reutilizar: paleta (cor primária, neutras, positivo/negativo), 1 família tipográfica, tamanhos de título/rótulo/KPI.
- Componentes padrão: cartão de KPI (valor, variação vs. período anterior), gráfico de linha temporal, barras ranqueadas, matriz, segmentadores de período/loja/canal.
- Medidas com nomes de negócio em português ("Receita Líquida", "Margem Bruta"), agrupadas em pastas de exibição; formatos consistentes (R$ com 2 casas, % com 1 casa).
- Cores com significado fixo (ex.: verde = bom, vermelho = ruim) e acessíveis para daltonismo; nunca depender só de cor.
- Antes de repetir um visual em outro dashboard, copiar do Dashboard Comercial (referência) em vez de recriar.
- Editar `.tmdl` e JSON do relatório **com o Power BI fechado**; ele sobrescreve ao salvar.
