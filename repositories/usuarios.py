from sqlalchemy import select
from sqlalchemy.orm import Session

from models.usuarios import User


class UsuariosRepository:
    def listar(self, session: Session) -> list[User]:
        return list(session.scalars(select(User)).all())

    def buscar(self, session: Session, usuario_id: int) -> User | None:
        return session.get(User, usuario_id)

    def criar(
        self,
        session: Session,
        name: str,
        fullname: str | None,
        cargo_id: int,
    ) -> User:
        registro = User(name=name, fullname=fullname, cargo_id=cargo_id)
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self,
        session: Session,
        usuario_id: int,
        name: str,
        fullname: str | None,
        cargo_id: int,
    ) -> User | None:
        registro = session.get(User, usuario_id)
        if registro is None:
            return None

        registro.name = name
        registro.fullname = fullname
        registro.cargo_id = cargo_id
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, usuario_id: int) -> bool:
        registro = session.get(User, usuario_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
