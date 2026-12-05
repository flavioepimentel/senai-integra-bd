from collections.abc import Iterator
from typing import Any

import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.engine import Engine
from sqlalchemy.engine.interfaces import DBAPIConnection
from sqlalchemy.orm import Session
from sqlalchemy.pool import ConnectionPoolEntry

from models import Base
from models.cargos import Cargos
from models.clientes import Cliente
from models.fornecedores import Fornecedor
from models.itens import Item
from models.usuarios import User


@pytest.fixture
def engine() -> Iterator[Engine]:
    test_engine = create_engine("sqlite://")

    @event.listens_for(test_engine, "connect")
    def enable_foreign_keys(
        connection: DBAPIConnection, _: ConnectionPoolEntry
    ) -> None:
        cursor = connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()

    Base.metadata.create_all(test_engine)
    yield test_engine
    test_engine.dispose()


@pytest.fixture
def session(engine: Engine) -> Iterator[Session]:
    with Session(engine) as test_session:
        yield test_session


@pytest.fixture
def related_records(session: Session) -> dict[str, Any]:
    cargo = Cargos(cargo="Vendedor")
    item = Item(nome="Notebook de referência", descricao="Modelo para testes")
    fornecedor = Fornecedor(
        name="Fornecedor de referência",
        documento="12345678000199",
        email="fornecedor@example.com",
    )
    cliente = Cliente(
        name="Cliente de referência",
        email="cliente@example.com",
        documento="12345678901",
    )
    session.add_all([cargo, item, fornecedor, cliente])
    session.flush()

    usuario = User(
        name="usuario_teste", fullname="Usuário de teste", cargo_id=cargo.id
    )
    session.add(usuario)
    session.flush()

    return {
        "cargo": cargo,
        "item": item,
        "fornecedor": fornecedor,
        "cliente": cliente,
        "usuario": usuario,
    }
