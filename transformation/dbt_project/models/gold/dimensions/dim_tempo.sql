{{ config(materialized='table') }}

/*
  Dimensão tempo: spine diária de {{ var("dim_inicio") }} a {{ var("dim_fim") }}.
  Inclui atributos de calendário, sazonalidade e feriados nacionais.

  DuckDB: generate_series() substitui GENERATE_DATE_ARRAY do BigQuery.
  EXTRACT(DOW FROM date): 0=Domingo … 6=Sábado (diferente do BigQuery onde 1=Dom 7=Sab).
*/

WITH spine AS (
    SELECT unnest(generate_series(
        DATE '{{ var("dim_inicio") }}',
        DATE '{{ var("dim_fim") }}',
        INTERVAL '1' DAY
    )) AS data_full
),
feriados AS (
    SELECT data FROM {{ ref('feriados_nacionais') }}
)
SELECT
    -- Surrogate key: YYYYMMDD como integer
    strftime(data_full, '%Y%m%d')::INTEGER                AS sk_tempo,
    data_full,

    -- Granularidades
    EXTRACT(YEAR     FROM data_full)::INTEGER             AS ano,
    EXTRACT(MONTH    FROM data_full)::INTEGER             AS mes,
    EXTRACT(DAY      FROM data_full)::INTEGER             AS dia,
    EXTRACT(QUARTER  FROM data_full)::INTEGER             AS trimestre,
    EXTRACT(WEEK     FROM data_full)::INTEGER             AS semana_iso,
    -- DuckDB DOW: 0=Domingo … 6=Sábado
    EXTRACT(DOW      FROM data_full)::INTEGER             AS dia_semana_num,

    -- Labels
    CASE EXTRACT(MONTH FROM data_full)
        WHEN 1  THEN 'Janeiro'   WHEN 2  THEN 'Fevereiro' WHEN 3  THEN 'Março'
        WHEN 4  THEN 'Abril'     WHEN 5  THEN 'Maio'      WHEN 6  THEN 'Junho'
        WHEN 7  THEN 'Julho'     WHEN 8  THEN 'Agosto'    WHEN 9  THEN 'Setembro'
        WHEN 10 THEN 'Outubro'   WHEN 11 THEN 'Novembro'  WHEN 12 THEN 'Dezembro'
    END                                                   AS nome_mes,

    -- DuckDB DOW: 0=Dom, 1=Seg, 2=Ter, 3=Qua, 4=Qui, 5=Sex, 6=Sab
    CASE EXTRACT(DOW FROM data_full)
        WHEN 0 THEN 'Domingo'      WHEN 1 THEN 'Segunda-feira' WHEN 2 THEN 'Terça-feira'
        WHEN 3 THEN 'Quarta-feira' WHEN 4 THEN 'Quinta-feira'  WHEN 5 THEN 'Sexta-feira'
        WHEN 6 THEN 'Sábado'
    END                                                   AS nome_dia_semana,

    CASE EXTRACT(QUARTER FROM data_full)
        WHEN 1 THEN 'Q1' WHEN 2 THEN 'Q2' WHEN 3 THEN 'Q3' WHEN 4 THEN 'Q4'
    END                                                   AS nome_trimestre,

    -- Flags
    EXTRACT(DOW FROM data_full) IN (0, 6)                 AS fl_fim_de_semana,
    (f.data IS NOT NULL)                                  AS fl_feriado_nacional,

    -- Black Friday: última sexta de novembro (DOW=5 no DuckDB)
    CASE
        WHEN EXTRACT(MONTH FROM data_full) = 11
             AND EXTRACT(DOW  FROM data_full) = 5
             AND EXTRACT(DAY  FROM data_full) >= 22
             AND EXTRACT(MONTH FROM data_full + INTERVAL '7' DAY) = 12
        THEN TRUE
        ELSE FALSE
    END                                                   AS fl_black_friday,

    strftime(data_full, '%Y-%m')                          AS ano_mes,
    strftime(data_full, '%Y') || '-Q' || EXTRACT(QUARTER FROM data_full)::VARCHAR
                                                          AS ano_trimestre

FROM spine s
LEFT JOIN feriados f ON f.data = s.data_full
