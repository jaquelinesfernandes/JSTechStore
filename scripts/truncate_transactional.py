"""
Trunca apenas as tabelas transacionais no Neon, preservando dados mestres
(clientes, produtos, lojas, fornecedores, etc.).

Usado no fluxo de geração em lotes:
  generate_data.py (lote N) → extract --mode full → truncate_transactional.py
  → generate_data.py --skip-ddl (lote N+1) → ...
"""

import logging
import os
import sys

import psycopg2
from dotenv import load_dotenv

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
load_dotenv()

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger(__name__)

TRANSACTIONAL_TABLES = """
    web_analytics.eventos_carrinho,
    web_analytics.sessoes,
    rh.comissoes,
    rh.metas,
    marketing.atribuicao,
    marketing.leads,
    financeiro.parcelas,
    financeiro.contas_receber,
    financeiro.lancamentos,
    financeiro.orcamentos,
    estoque.movimentacoes,
    estoque.saldo_estoque,
    logistica.entregas,
    vendas.devolucoes,
    vendas.itens_pedido,
    vendas.pedidos,
    clientes.techpoints
"""

PRESERVED = [
    "clientes.clientes",
    "clientes.enderecos",
    "rh.lojas",
    "rh.vendedores",
    "produtos.categorias",
    "produtos.fornecedores",
    "produtos.produtos",
    "produtos.precos",
    "logistica.transportadoras",
    "logistica.modalidades",
    "marketing.campanhas",
]


def main() -> None:
    db_url = os.environ.get("DATABASE_URL", "")
    if not db_url:
        log.error("DATABASE_URL não definida.")
        sys.exit(1)

    conn = psycopg2.connect(db_url)
    try:
        with conn.cursor() as cur:
            # Verificar contagens antes
            cur.execute("SELECT COUNT(*) FROM vendas.pedidos")
            before = cur.fetchone()[0]
            log.info(f"Pedidos antes do truncate: {before:,}")

            cur.execute(f"TRUNCATE TABLE {TRANSACTIONAL_TABLES} CASCADE")
            conn.commit()

            cur.execute("SELECT COUNT(*) FROM vendas.pedidos")
            after = cur.fetchone()[0]
            log.info(f"Pedidos após truncate: {after:,}")

            # Confirmar que dados mestres foram preservados
            for t in PRESERVED:
                cur.execute(f"SELECT COUNT(*) FROM {t}")
                n = cur.fetchone()[0]
                log.info(f"  {t:<40} {n:>8,} registros preservados")

    finally:
        conn.close()
    log.info("Truncate transacional concluído. Dados mestres preservados.")


if __name__ == "__main__":
    main()
