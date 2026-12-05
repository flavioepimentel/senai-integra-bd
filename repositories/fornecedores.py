from sqlalchemy import select
from sqlalchemy.orm import Session

from models.fornecedores import Fornecedor


class FornecedoresRepository:
    def listar(self, session: Session) -> list[Fornecedor]:
        return list(session.scalars(select(Fornecedor)).all())

    def buscar(
        self, session: Session, fornecedor_id: int
    ) -> Fornecedor | None:
        return session.get(Fornecedor, fornecedor_id)

    def criar(
        self, session: Session, name: str, documento: str, email: str
    ) -> Fornecedor:
        registro = Fornecedor(name=name, documento=documento, email=email)
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self,
        session: Session,
        fornecedor_id: int,
        name: str,
        documento: str,
        email: str,
    ) -> Fornecedor | None:
        registro = session.get(Fornecedor, fornecedor_id)
        if registro is None:
            return None

        registro.name = name
        registro.documento = documento
        registro.email = email
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, fornecedor_id: int) -> bool:
        registro = session.get(Fornecedor, fornecedor_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
