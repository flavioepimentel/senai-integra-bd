from datetime import datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.vendas import Vendas


class VendasRepository:
    def listar(self, session: Session) -> list[Vendas]:
        return list(session.scalars(select(Vendas)).all())

    def buscar(self, session: Session, venda_id: int) -> Vendas | None:
        return session.get(Vendas, venda_id)

    def criar(
        self,
        session: Session,
        data_venda: datetime,
        item_id: int,
        quantidade: int,
        user_id: int,
        cliente_id: int,
    ) -> Vendas:
        registro = Vendas(
            data_venda=data_venda,
            item_id=item_id,
            quantidade=quantidade,
            user_id=user_id,
            cliente_id=cliente_id,
        )
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self,
        session: Session,
        venda_id: int,
        data_venda: datetime,
        item_id: int,
        quantidade: int,
        user_id: int,
        cliente_id: int,
    ) -> Vendas | None:
        registro = session.get(Vendas, venda_id)
        if registro is None:
            return None

        registro.data_venda = data_venda
        registro.item_id = item_id
        registro.quantidade = quantidade
        registro.user_id = user_id
        registro.cliente_id = cliente_id
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, venda_id: int) -> bool:
        registro = session.get(Vendas, venda_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
