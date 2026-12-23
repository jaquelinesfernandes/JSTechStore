"""
Cria/atualiza as 29 tabelas externas no BigQuery (dataset 'bronze')
apontando para os arquivos Parquet no GCS.

Usa Hive Partitioning AUTO para que BigQuery reconheça year=/month=/day=
como colunas de partição — permite filtros eficientes no dbt incremental.

Uso:
    python scripts/setup_bq_external_tables.py
    python scripts/setup_bq_external_tables.py --dry-run
"""

import argparse
import os
import sys

from dotenv import load_dotenv

load_dotenv()

GCS_BUCKET = os.environ["GCS_BUCKET"]
GCP_PROJECT = os.environ["GCP_PROJECT"]
BQ_DATASET = os.getenv("BQ_BRONZE_DATASET", "bronze")
BQ_LOCATION = os.getenv("BQ_LOCATION", "southamerica-east1")

TABLES = [
    ("vendas", "pedidos"),
    ("vendas", "itens_pedido"),
    ("vendas", "devolucoes"),
    ("clientes", "clientes"),
    ("clientes", "enderecos"),
    ("clientes", "techpoints"),
    ("produtos", "produtos"),
    ("produtos", "categorias"),
    ("produtos", "fornecedores"),
    ("produtos", "precos"),
    ("estoque", "saldo_estoque"),
    ("estoque", "movimentacoes"),
    ("logistica", "entregas"),
    ("logistica", "transportadoras"),
    ("logistica", "modalidades"),
    ("financeiro", "lancamentos"),
    ("financeiro", "parcelas"),
    ("financeiro", "contas_receber"),
    ("financeiro", "orcamentos"),
    ("marketing", "campanhas"),
    ("marketing", "leads"),
    ("marketing", "atribuicao"),
    ("rh", "lojas"),
    ("rh", "vendedores"),
    ("rh", "metas"),
    ("rh", "comissoes"),
    ("web_analytics", "sessoes"),
    ("web_analytics", "eventos_carrinho"),
]


def create_external_table(client, schema: str, table: str, dry_run: bool) -> None:
    from google.cloud import bigquery

    bq_table_id = f"{GCP_PROJECT}.{BQ_DATASET}.{schema}__{table}"
    gcs_prefix = f"gs://{GCS_BUCKET}/{schema}/{table}/"
    gcs_uri = f"{gcs_prefix}**/*.parquet"

    if dry_run:
        print(f"  [dry-run] {bq_table_id}  ←  {gcs_uri}")
        return

    ext_config = bigquery.ExternalConfig("PARQUET")
    ext_config.source_uris = [gcs_uri]

    hive_opts = bigquery.HivePartitioningOptions()
    hive_opts.mode = "AUTO"
    hive_opts.source_uri_prefix = gcs_prefix
    ext_config.hive_partitioning = hive_opts

    bq_table = bigquery.Table(bq_table_id)
    bq_table.external_data_configuration = ext_config

    client.delete_table(bq_table_id, not_found_ok=True)
    client.create_table(bq_table)
    print(f"  ✓ {bq_table_id}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    from google.cloud import bigquery

    client = bigquery.Client(project=GCP_PROJECT, location=BQ_LOCATION)

    print(
        f"{'[DRY-RUN] ' if args.dry_run else ''}Criando {len(TABLES)} external tables em {GCP_PROJECT}.{BQ_DATASET}..."
    )
    for schema, table in TABLES:
        try:
            create_external_table(client, schema, table, args.dry_run)
        except Exception as exc:  # noqa: BLE001
            print(f"  ✗ {schema}.{table}: {exc}")
            return 1

    print(f"\nConcluído — {len(TABLES)} tabelas {'mapeadas' if args.dry_run else 'criadas'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
