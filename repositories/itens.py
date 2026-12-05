from sqlalchemy import select
from sqlalchemy.orm import Session

from models.itens import Item


class ItensRepository:
    def listar(self, session: Session) -> list[Item]:
        return list(session.scalars(select(Item)).all())

    def buscar(self, session: Session, item_id: int) -> Item | None:
        return session.get(Item, item_id)

    def criar(self, session: Session, nome: str, descricao: str) -> Item:
        registro = Item(nome=nome, descricao=descricao)
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self, session: Session, item_id: int, nome: str, descricao: str
    ) -> Item | None:
        registro = session.get(Item, item_id)
        if registro is None:
            return None

        registro.nome = nome
        registro.descricao = descricao
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, item_id: int) -> bool:
        registro = session.get(Item, item_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
