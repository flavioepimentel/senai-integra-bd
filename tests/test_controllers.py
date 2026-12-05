from datetime import datetime
from decimal import Decimal

import pytest
from fastapi import HTTPException, Response
from sqlalchemy.orm import Session

from controllers.cargos import CargosController
from controllers.clientes import ClientesController
from controllers.compra import ComprasController
from controllers.fornecedores import FornecedoresController
from controllers.itens import ItensController
from controllers.preco_venda import PrecoVendaController
from controllers.usuarios import UsuariosController
from controllers.vendas import VendasController
from schemas import (
    CargoPayload,
    ClientePayload,
    CompraPayload,
    FornecedorPayload,
    ItemPayload,
    PrecoVendaPayload,
    UsuarioPayload,
    VendaPayload,
)


@pytest.mark.parametrize(
    "controller_type, payload_factory, field, initial_value, updated_value",
    [
        pytest.param(
            CargosController,
            lambda records: (
                CargoPayload(cargo="Atendente"),
                CargoPayload(cargo="Supervisor"),
            ),
            "cargo",
            "Atendente",
            "Supervisor",
            id="cargos",
        ),
        pytest.param(
            ClientesController,
            lambda records: (
                ClientePayload(
                    name="Cliente de teste",
                    email="teste@example.com",
                    documento="22222222222",
                ),
                ClientePayload(
                    name="Cliente atualizado",
                    email="novo@example.com",
                    documento="33333333333",
                ),
            ),
            "name",
            "Cliente de teste",
            "Cliente atualizado",
            id="clientes",
        ),
        pytest.param(
            ComprasController,
            lambda records: (
                CompraPayload(
                    item_id=records["item"].id,
                    fornecedor_id=records["fornecedor"].id,
                    quantidade=4,
                    preco=50.0,
                    total=200.0,
                ),
                CompraPayload(
                    item_id=records["item"].id,
                    fornecedor_id=records["fornecedor"].id,
                    quantidade=6,
                    preco=55.0,
                    total=330.0,
                ),
            ),
            "quantidade",
            4,
            6,
            id="compras",
        ),
        pytest.param(
            FornecedoresController,
            lambda records: (
                FornecedorPayload(
                    name="Fornecedor teste",
                    documento="22222222000199",
                    email="teste@fornecedor.com",
                ),
                FornecedorPayload(
                    name="Fornecedor atualizado",
                    documento="33333333000199",
                    email="novo@fornecedor.com",
                ),
            ),
            "name",
            "Fornecedor teste",
            "Fornecedor atualizado",
            id="fornecedores",
        ),
        pytest.param(
            ItensController,
            lambda records: (
                ItemPayload(nome="Mouse sem fio", descricao="Mouse de teste"),
                ItemPayload(nome="Mouse gamer", descricao="Mouse atualizado"),
            ),
            "nome",
            "Mouse sem fio",
            "Mouse gamer",
            id="itens",
        ),
        pytest.param(
            PrecoVendaController,
            lambda records: (
                PrecoVendaPayload(
                    preco_venda=Decimal("149.90"),
                    data_alteracao=datetime(2026, 1, 1),
                    data_vigencia=datetime(2026, 1, 2),
                    item_id=records["item"].id,
                ),
                PrecoVendaPayload(
                    preco_venda=Decimal("159.90"),
                    data_alteracao=datetime(2026, 2, 1),
                    data_vigencia=datetime(2026, 2, 2),
                    item_id=records["item"].id,
                ),
            ),
            "preco_venda",
            Decimal("149.90"),
            Decimal("159.90"),
            id="precos-venda",
        ),
        pytest.param(
            UsuariosController,
            lambda records: (
                UsuarioPayload(
                    name="operador_teste",
                    fullname="Operador de teste",
                    cargo_id=records["cargo"].id,
                ),
                UsuarioPayload(
                    name="operador_atualizado",
                    fullname="Operador atualizado",
                    cargo_id=records["cargo"].id,
                ),
            ),
            "name",
            "operador_teste",
            "operador_atualizado",
            id="usuarios",
        ),
        pytest.param(
            VendasController,
            lambda records: (
                VendaPayload(
                    data_venda=datetime(2026, 3, 1),
                    item_id=records["item"].id,
                    quantidade=1,
                    user_id=records["usuario"].id,
                    cliente_id=records["cliente"].id,
                ),
                VendaPayload(
                    data_venda=datetime(2026, 3, 2),
                    item_id=records["item"].id,
                    quantidade=2,
                    user_id=records["usuario"].id,
                    cliente_id=records["cliente"].id,
                ),
            ),
            "quantidade",
            1,
            2,
            id="vendas",
        ),
    ],
)
def test_controller_supports_create_read_update_and_delete(
    controller_type,
    payload_factory,
    field: str,
    initial_value,
    updated_value,
    session: Session,
    related_records: dict,
) -> None:
    controller = controller_type()
    create_payload, update_payload = payload_factory(related_records)

    created = controller.criar(create_payload, session)
    assert getattr(created, field) == initial_value
    assert created.id in [record.id for record in controller.listar(session)]
    assert controller.ler(created.id, session).id == created.id

    updated = controller.editar(created.id, update_payload, session)
    assert getattr(updated, field) == updated_value

    deleted = controller.deletar(created.id, session)
    assert isinstance(deleted, Response)
    assert deleted.status_code == 204

    with pytest.raises(HTTPException) as error:
        controller.ler(created.id, session)
    assert error.value.status_code == 404

    with pytest.raises(HTTPException) as error:
        controller.editar(created.id, update_payload, session)
    assert error.value.status_code == 404

    with pytest.raises(HTTPException) as error:
        controller.deletar(created.id, session)
    assert error.value.status_code == 404


def test_controller_returns_conflict_when_deleting_referenced_cargo(
    session: Session, related_records: dict
) -> None:
    controller = CargosController()

    with pytest.raises(HTTPException) as error:
        controller.deletar(related_records["cargo"].id, session)

    assert error.value.status_code == 409
