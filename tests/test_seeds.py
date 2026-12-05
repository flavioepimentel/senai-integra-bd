from sqlalchemy import func, select
from sqlalchemy.orm import Session

from models.cargos import Cargos
from models.clientes import Cliente
from models.compras import Compras
from models.fornecedores import Fornecedor
from models.itens import Item
from models.preco_venda import PrecoVenda
from models.usuarios import User
from models.vendas import Vendas
from seeds.seed import seed_store


def test_seed_store_is_idempotent(session: Session) -> None:
    seed_store(session)
    session.flush()

    seeded_counts = {
        model: session.scalar(select(func.count()).select_from(model))
        for model in (
            Cargos,
            Cliente,
            Compras,
            Fornecedor,
            Item,
            PrecoVenda,
            User,
            Vendas,
        )
    }
    assert seeded_counts == {
        Cargos: 2,
        Cliente: 3,
        Compras: 6,
        Fornecedor: 3,
        Item: 6,
        PrecoVenda: 6,
        User: 3,
        Vendas: 3,
    }

    seed_store(session)
    session.flush()

    assert {
        model: session.scalar(select(func.count()).select_from(model))
        for model in seeded_counts
    } == seeded_counts
