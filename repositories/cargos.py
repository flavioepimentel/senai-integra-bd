from sqlalchemy import select
from sqlalchemy.orm import Session

from models.cargos import Cargos


class CargosRepository:
    def listar(self, session: Session) -> list[Cargos]:
        return list(session.scalars(select(Cargos)).all())

    def buscar(self, session: Session, cargo_id: int) -> Cargos | None:
        return session.get(Cargos, cargo_id)

    def criar(self, session: Session, cargo: str) -> Cargos:
        registro = Cargos(cargo=cargo)
        session.add(registro)
        session.commit()
        session.refresh(registro)
        return registro

    def atualizar(
        self, session: Session, cargo_id: int, cargo: str
    ) -> Cargos | None:
        registro = session.get(Cargos, cargo_id)
        if registro is None:
            return None

        registro.cargo = cargo
        session.commit()
        session.refresh(registro)
        return registro

    def deletar(self, session: Session, cargo_id: int) -> bool:
        registro = session.get(Cargos, cargo_id)
        if registro is None:
            return False

        session.delete(registro)
        session.commit()
        return True
