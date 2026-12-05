from sqlalchemy import select
from sqlalchemy.orm import Session

from models.clientes import Cliente


class ClientesRepository:
    def listar(self, session: Session) -> list[Cliente]:
        return list(session.scalars(select(Cliente)).all())

    def buscar(self, session: Session, cliente_id: int) -> Cliente | None:
        return session.get(Cliente, cliente_id)

    def criar(
        self, session: Session, name: str, email: str, documento: str
    ) -> Cliente:
        registro = Cliente(name=name, email=email, documento=documento)
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self,
        session: Session,
        cliente_id: int,
        name: str,
        email: str,
        documento: str,
    ) -> Cliente | None:
        registro = session.get(Cliente, cliente_id)
        if registro is None:
            return None

        registro.name = name
        registro.email = email
        registro.documento = documento
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, cliente_id: int) -> bool:
        registro = session.get(Cliente, cliente_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
