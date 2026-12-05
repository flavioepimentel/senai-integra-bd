from datetime import datetime
from decimal import Decimal
from typing import TypeVar

from sqlalchemy import select
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Base
from models.cargos import Cargos
from models.clientes import Cliente
from models.compras import Compras
from models.fornecedores import Fornecedor
from models.itens import Item
from models.preco_venda import PrecoVenda
from models.usuarios import User
from models.vendas import Vendas


Model = TypeVar("Model", bound=Base)


def _get_or_create(
    session: Session,
    model: type[Model],
    lookup: dict[str, object],
    values: dict[str, object],
) -> Model:
    registro = session.scalar(select(model).filter_by(**lookup))
    if registro is None:
        registro = model(**values)
        session.add(registro)
        session.flush()
    return registro


def seed_store(session: Session) -> None:
    cargos = {
        "Administrador": _get_or_create(
            session,
            Cargos,
            {"cargo": "Administrador"},
            {"cargo": "Administrador"},
        ),
        "Vendedor": _get_or_create(
            session,
            Cargos,
            {"cargo": "Vendedor"},
            {"cargo": "Vendedor"},
        ),
    }

    fornecedores = {
        documento: _get_or_create(
            session,
            Fornecedor,
            {"documento": documento},
            {"name": name, "documento": documento, "email": email},
        )
        for name, documento, email in [
            (
                "Tech Distribuidora",
                "10000000000101",
                "vendas@techdistribuidora.example",
            ),
            ("Byte Atacado", "10000000000102", "contato@byteatacado.example"),
            ("AudioTech", "10000000000103", "pedidos@audiotech.example"),
        ]
    }

    itens = {
        nome: _get_or_create(
            session,
            Item,
            {"nome": nome},
            {"nome": nome, "descricao": descricao},
        )
        for nome, descricao in [
            ("Notebook Lenovo IdeaPad", "Notebook 15 polegadas, 16 GB RAM, 512 GB SSD"),
            ("SSD Kingston NV2 1 TB", "SSD NVMe PCIe 4.0 para armazenamento"),
            ("Teclado Logitech K380", "Teclado Bluetooth compacto"),
            ("Mouse Logitech G305", "Mouse sem fio para jogos"),
            ("Monitor LG UltraGear 24", "Monitor IPS Full HD de 144 Hz"),
            ("Headset JBL Quantum 100", "Headset com microfone para jogos"),
        ]
    }

    clientes = {
        documento: _get_or_create(
            session,
            Cliente,
            {"documento": documento},
            {"name": name, "email": email, "documento": documento},
        )
        for name, email, documento in [
            ("Marina Costa", "marina.costa@example.com", "20000000001"),
            ("Rafael Mendes", "rafael.mendes@example.com", "20000000002"),
            ("Camila Rocha", "camila.rocha@example.com", "20000000003"),
        ]
    }

    usuarios = {
        name: _get_or_create(
            session,
            User,
            {"name": name},
            {"name": name, "fullname": fullname, "cargo_id": cargo.id},
        )
        for name, fullname, cargo in [
            ("admin", "Administrador da loja", cargos["Administrador"]),
            ("vendedor01", "Lucas Almeida", cargos["Vendedor"]),
            ("vendedor02", "Beatriz Souza", cargos["Vendedor"]),
        ]
    }

    data_base = datetime(2026, 12, 5, 9, 0)
    preco_por_item = {
        "Notebook Lenovo IdeaPad": Decimal("3899.90"),
        "SSD Kingston NV2 1 TB": Decimal("449.90"),
        "Teclado Logitech K380": Decimal("249.90"),
        "Mouse Logitech G305": Decimal("299.90"),
        "Monitor LG UltraGear 24": Decimal("1199.90"),
        "Headset JBL Quantum 100": Decimal("219.90"),
    }
    fornecedor_por_item = {
        "Notebook Lenovo IdeaPad": "10000000000101",
        "SSD Kingston NV2 1 TB": "10000000000102",
        "Teclado Logitech K380": "10000000000102",
        "Mouse Logitech G305": "10000000000102",
        "Monitor LG UltraGear 24": "10000000000101",
        "Headset JBL Quantum 100": "10000000000103",
    }

    for nome, item in itens.items():
        preco_venda = preco_por_item[nome]
        fornecedor = fornecedores[fornecedor_por_item[nome]]
        custo = (preco_venda * Decimal("0.70")).quantize(Decimal("0.01"))
        quantidade = 5

        _get_or_create(
            session,
            PrecoVenda,
            {"item_id": item.id, "data_vigencia": data_base},
            {
                "preco_venda": preco_venda,
                "data_alteracao": data_base,
                "data_vigencia": data_base,
                "item_id": item.id,
            },
        )
        _get_or_create(
            session,
            Compras,
            {"item_id": item.id, "fornecedor_id": fornecedor.id},
            {
                "item_id": item.id,
                "fornecedor_id": fornecedor.id,
                "quantidade": quantidade,
                "preco": float(custo),
                "total": float(custo * quantidade),
            },
        )

    vendas_demo = [
        (
            datetime(2026, 12, 5, 10, 15),
            "Notebook Lenovo IdeaPad",
            1,
            "vendedor01",
            "20000000001",
        ),
        (
            datetime(2026, 12, 5, 10, 42),
            "SSD Kingston NV2 1 TB",
            2,
            "vendedor02",
            "20000000002",
        ),
        (
            datetime(2026, 12, 5, 11, 5),
            "Headset JBL Quantum 100",
            1,
            "vendedor01",
            "20000000003",
        ),
    ]

    for data_venda, nome_item, quantidade, nome_usuario, documento_cliente in vendas_demo:
        item = itens[nome_item]
        usuario = usuarios[nome_usuario]
        cliente = clientes[documento_cliente]
        _get_or_create(
            session,
            Vendas,
            {
                "data_venda": data_venda,
                "item_id": item.id,
                "user_id": usuario.id,
                "cliente_id": cliente.id,
            },
            {
                "data_venda": data_venda,
                "item_id": item.id,
                "quantidade": quantidade,
                "user_id": usuario.id,
                "cliente_id": cliente.id,
            },
        )


def main() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal.begin() as session:
        seed_store(session)
    print("Dados de demonstração da TechStore inseridos.")


if __name__ == "__main__":
    main()
