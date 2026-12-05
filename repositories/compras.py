from sqlalchemy import select
from sqlalchemy.orm import Session

from models.compras import Compras


class ComprasRepository:
    def listar(self, session: Session) -> list[Compras]:
        return list(session.scalars(select(Compras)).all())

    def buscar(self, session: Session, compra_id: int) -> Compras | None:
        return session.get(Compras, compra_id)

    def criar(
        self,
        session: Session,
        item_id: int,
        fornecedor_id: int,
        quantidade: int,
        preco: float,
        total: float,
    ) -> Compras:
        registro = Compras(
            item_id=item_id,
            fornecedor_id=fornecedor_id,
            quantidade=quantidade,
            preco=preco,
            total=total,
        )
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self,
        session: Session,
        compra_id: int,
        item_id: int,
        fornecedor_id: int,
        quantidade: int,
        preco: float,
        total: float,
    ) -> Compras | None:
        registro = session.get(Compras, compra_id)
        if registro is None:
            return None

        registro.item_id = item_id
        registro.fornecedor_id = fornecedor_id
        registro.quantidade = quantidade
        registro.preco = preco
        registro.total = total
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, compra_id: int) -> bool:
        registro = session.get(Compras, compra_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
