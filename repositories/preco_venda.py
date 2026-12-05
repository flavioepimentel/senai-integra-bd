from datetime import datetime
from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session

from models.preco_venda import PrecoVenda


class PrecoVendaRepository:
    def listar(self, session: Session) -> list[PrecoVenda]:
        return list(session.scalars(select(PrecoVenda)).all())

    def buscar(
        self, session: Session, preco_venda_id: int
    ) -> PrecoVenda | None:
        return session.get(PrecoVenda, preco_venda_id)

    def criar(
        self,
        session: Session,
        preco_venda: Decimal,
        data_alteracao: datetime,
        data_vigencia: datetime,
        item_id: int,
    ) -> PrecoVenda:
        registro = PrecoVenda(
            preco_venda=preco_venda,
            data_alteracao=data_alteracao,
            data_vigencia=data_vigencia,
            item_id=item_id,
        )
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self,
        session: Session,
        preco_venda_id: int,
        preco_venda: Decimal,
        data_alteracao: datetime,
        data_vigencia: datetime,
        item_id: int,
    ) -> PrecoVenda | None:
        registro = session.get(PrecoVenda, preco_venda_id)
        if registro is None:
            return None

        registro.preco_venda = preco_venda
        registro.data_alteracao = data_alteracao
        registro.data_vigencia = data_vigencia
        registro.item_id = item_id
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, preco_venda_id: int) -> bool:
        registro = session.get(PrecoVenda, preco_venda_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
