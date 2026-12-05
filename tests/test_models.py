from collections.abc import Iterator
from datetime import datetime
from decimal import Decimal

import pytest
from sqlalchemy import DateTime, create_engine, inspect
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

from models.cargos import Cargos
from models.clientes import Cliente
from models.compras import Compras
from models.declarative_base import Base
from models.fornecedores import Fornecedor
from models.itens import Item
from models.preco_venda import PrecoVenda
from models.usuarios import User
from models.vendas import Vendas


@pytest.fixture
def engine() -> Iterator[Engine]:
    test_engine = create_engine("sqlite://")
    Base.metadata.create_all(test_engine)
    yield test_engine
    test_engine.dispose()


@pytest.fixture
def session(engine: Engine) -> Iterator[Session]:
    with Session(engine) as test_session:
        yield test_session


def test_all_model_tables_include_datetime_audit_columns(engine: Engine) -> None:
    expected_tables = {
        "cargos",
        "clientes",
        "compras",
        "fornecedores",
        "itens",
        "precos_venda",
        "user_account",
        "vendas",
    }
    inspector = inspect(engine)

    assert set(inspector.get_table_names()) == expected_tables

    for table_name in expected_tables:
        columns = {
            column["name"]: column
            for column in inspector.get_columns(table_name)
        }
        for column_name in ("created_at", "updated_at"):
            assert isinstance(columns[column_name]["type"], DateTime)


def test_foreign_keys_reference_expected_tables() -> None:
    expected_foreign_keys = {
        "compras": {
            "item_id": "itens.id",
            "fornecedor_id": "fornecedores.id",
        },
        "precos_venda": {"item_id": "itens.id"},
        "user_account": {"cargo_id": "cargos.id"},
        "vendas": {
            "item_id": "itens.id",
            "user_id": "user_account.id",
            "cliente_id": "clientes.id",
        },
    }

    for table_name, columns in expected_foreign_keys.items():
        table = Base.metadata.tables[table_name]
        for column_name, target in columns.items():
            assert {
                foreign_key.target_fullname
                for foreign_key in table.c[column_name].foreign_keys
            } == {target}


def test_model_relationships_persist_and_navigate(session: Session) -> None:
    cargo = Cargos(cargo="Vendedor")
    user = User(name="Ana", fullname="Ana Silva", cargo=cargo)
    cliente = Cliente(
        name="Cliente de teste",
        email="cliente@example.com",
        documento="123456789",
    )
    fornecedor = Fornecedor(
        name="Fornecedor de teste",
        documento="987654321",
        email="fornecedor@example.com",
    )
    item = Item(nome="Teclado", descricao="Teclado mecânico")
    compra = Compras(
        item=item,
        fornecedor=fornecedor,
        quantidade=5,
        preco=100.0,
        total=500.0,
    )
    preco = PrecoVenda(
        item=item,
        preco_venda=Decimal("129.90"),
        data_alteracao=datetime(2026, 1, 1),
        data_vigencia=datetime(2026, 1, 2),
    )
    venda = Vendas(
        data_venda=datetime(2026, 1, 3),
        item=item,
        quantidade=1,
        user=user,
        cliente=cliente,
    )
    session.add_all([compra, preco, venda])
    session.flush()

    assert all(
        isinstance(value, datetime)
        for model in (cargo, user, cliente, fornecedor, item, compra, preco, venda)
        for value in (model.created_at, model.updated_at)
    )

    session.expire_all()
    persisted_sale = session.get(Vendas, venda.id)
    persisted_item = session.get(Item, item.id)
    persisted_supplier = session.get(Fornecedor, fornecedor.id)
    persisted_cliente = session.get(Cliente, cliente.id)
    persisted_user = session.get(User, user.id)
    persisted_cargo = session.get(Cargos, cargo.id)

    assert persisted_sale is not None
    assert persisted_item is not None
    assert persisted_supplier is not None
    assert persisted_cliente is not None
    assert persisted_user is not None
    assert persisted_cargo is not None

    assert persisted_sale.item.nome == "Teclado"
    assert persisted_sale.user.name == "Ana"
    assert persisted_sale.cliente.documento == "123456789"
    assert persisted_item.compras[0].fornecedor.name == "Fornecedor de teste"
    assert persisted_item.precos_venda[0].preco_venda == Decimal("129.90")
    assert persisted_item.vendas[0].id == persisted_sale.id
    assert persisted_supplier.compras[0].id == compra.id
    assert persisted_cliente.vendas[0].id == persisted_sale.id
    assert persisted_user.vendas[0].id == persisted_sale.id
    assert persisted_user.cargo.cargo == "Vendedor"
    assert persisted_cargo.usuarios[0].id == user.id
