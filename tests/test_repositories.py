from datetime import datetime
from decimal import Decimal

import pytest
from sqlalchemy.orm import Session

from repositories.cargos import CargosRepository
from repositories.clientes import ClientesRepository
from repositories.compras import ComprasRepository
from repositories.fornecedores import FornecedoresRepository
from repositories.itens import ItensRepository
from repositories.preco_venda import PrecoVendaRepository
from repositories.usuarios import UsuariosRepository
from repositories.vendas import VendasRepository


@pytest.mark.parametrize(
    "repository_type, argument_factory, field, initial_value, updated_value",
    [
        pytest.param(
            CargosRepository,
            lambda records: (("Atendente",), ("Supervisor",)),
            "cargo",
            "Atendente",
            "Supervisor",
            id="cargos",
        ),
        pytest.param(
            ClientesRepository,
            lambda records: (
                ("Cliente de teste", "teste@example.com", "22222222222"),
                ("Cliente atualizado", "novo@example.com", "33333333333"),
            ),
            "name",
            "Cliente de teste",
            "Cliente atualizado",
            id="clientes",
        ),
        pytest.param(
            ComprasRepository,
            lambda records: (
                (records["item"].id, records["fornecedor"].id, 4, 50.0, 200.0),
                (records["item"].id, records["fornecedor"].id, 6, 55.0, 330.0),
            ),
            "quantidade",
            4,
            6,
            id="compras",
        ),
        pytest.param(
            FornecedoresRepository,
            lambda records: (
                ("Fornecedor teste", "22222222000199", "teste@fornecedor.com"),
                ("Fornecedor atualizado", "33333333000199", "novo@fornecedor.com"),
            ),
            "name",
            "Fornecedor teste",
            "Fornecedor atualizado",
            id="fornecedores",
        ),
        pytest.param(
            ItensRepository,
            lambda records: (
                ("Mouse sem fio", "Mouse de teste"),
                ("Mouse gamer", "Mouse atualizado"),
            ),
            "nome",
            "Mouse sem fio",
            "Mouse gamer",
            id="itens",
        ),
        pytest.param(
            PrecoVendaRepository,
            lambda records: (
                (
                    Decimal("149.90"),
                    datetime(2026, 1, 1),
                    datetime(2026, 1, 2),
                    records["item"].id,
                ),
                (
                    Decimal("159.90"),
                    datetime(2026, 2, 1),
                    datetime(2026, 2, 2),
                    records["item"].id,
                ),
            ),
            "preco_venda",
            Decimal("149.90"),
            Decimal("159.90"),
            id="precos-venda",
        ),
        pytest.param(
            UsuariosRepository,
            lambda records: (
                ("operador_teste", "Operador de teste", records["cargo"].id),
                ("operador_atualizado", "Operador atualizado", records["cargo"].id),
            ),
            "name",
            "operador_teste",
            "operador_atualizado",
            id="usuarios",
        ),
        pytest.param(
            VendasRepository,
            lambda records: (
                (
                    datetime(2026, 3, 1),
                    records["item"].id,
                    1,
                    records["usuario"].id,
                    records["cliente"].id,
                ),
                (
                    datetime(2026, 3, 2),
                    records["item"].id,
                    2,
                    records["usuario"].id,
                    records["cliente"].id,
                ),
            ),
            "quantidade",
            1,
            2,
            id="vendas",
        ),
    ],
)
def test_repository_supports_create_read_update_and_delete(
    repository_type,
    argument_factory,
    field: str,
    initial_value,
    updated_value,
    session: Session,
    related_records: dict,
) -> None:
    repository = repository_type()
    create_args, update_args = argument_factory(related_records)

    created = repository.criar(session, *create_args)
    assert getattr(created, field) == initial_value
    assert repository.buscar(session, created.id) is not None
    assert created.id in [record.id for record in repository.listar(session)]

    updated = repository.atualizar(session, created.id, *update_args)
    assert updated is not None
    assert getattr(updated, field) == updated_value

    assert repository.deletar(session, created.id)
    assert repository.buscar(session, created.id) is None
    assert repository.atualizar(session, created.id, *update_args) is None
    assert not repository.deletar(session, created.id)
