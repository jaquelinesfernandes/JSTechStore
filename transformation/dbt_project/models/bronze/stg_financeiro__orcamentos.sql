{{ config(unique_key=['id_loja', 'canal_venda', 'ano', 'mes']) }}

WITH source AS (
    SELECT *
    FROM read_parquet('{{ var("bronze_path") }}/financeiro/orcamentos/**/*.parquet', union_by_name := true)
    {% if is_incremental() %}
    WHERE _ingested_at::TIMESTAMPTZ > (
        SELECT COALESCE(MAX(_ingested_at::TIMESTAMPTZ), '1970-01-01'::TIMESTAMPTZ)
        FROM {{ this }}
    )
    {% endif %}
),
deduplicado AS (
    -- Deduplica pela chave de negócio: um orçamento por loja × canal × mês
    -- Múltiplos batches de geração podem inserir metas diferentes para o mesmo período;
    -- mantém a entrada mais recente (_ingested_at DESC).
    SELECT *, ROW_NUMBER() OVER (
        PARTITION BY id_loja, canal_venda, ano, mes
        ORDER BY _ingested_at DESC, updated_at DESC
    ) AS rn
    FROM source
)
SELECT
    id_orcamento::INTEGER             AS id_orcamento,
    id_loja::INTEGER                  AS id_loja,
    canal_venda::VARCHAR              AS canal_venda,
    ano::INTEGER                      AS ano,
    mes::INTEGER                      AS mes,
    valor_meta_receita::NUMERIC(14,2) AS valor_meta_receita,
    valor_meta_margem::NUMERIC(14,2)  AS valor_meta_margem,
    qtd_meta_pedidos::INTEGER         AS qtd_meta_pedidos,
    updated_at::TIMESTAMPTZ           AS updated_at,
    _ingested_at::TIMESTAMPTZ         AS _ingested_at
FROM deduplicado WHERE rn = 1
