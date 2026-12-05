from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_session
from models.cargos import Cargos
from repositories.cargos import CargosRepository
from schemas import CargoPayload, CargoResponse

from .errors import ControllerErrors


class CargosController:
    def __init__(self) -> None:
        self.repository = CargosRepository()
        self.router = APIRouter(prefix="/cargos", tags=["cargos"])
        self.router.add_api_route(
            "", self.criar, methods=["POST"], response_model=CargoResponse,
            status_code=status.HTTP_201_CREATED,
        )
        self.router.add_api_route(
            "", self.listar, methods=["GET"],
            response_model=list[CargoResponse],
        )
        self.router.add_api_route(
            "/{cargo_id}", self.ler, methods=["GET"],
            response_model=CargoResponse,
        )
        self.router.add_api_route(
            "/{cargo_id}", self.editar, methods=["PUT"],
            response_model=CargoResponse,
        )
        self.router.add_api_route(
            "/{cargo_id}", self.deletar, methods=["DELETE"],
            status_code=status.HTTP_204_NO_CONTENT,
        )

    def criar(
        self, payload: CargoPayload, session: Session = Depends(get_session)
    ) -> Cargos:
        try:
            return self.repository.criar(session, payload.cargo)
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)

    def listar(self, session: Session = Depends(get_session)) -> list[Cargos]:
        return self.repository.listar(session)

    def ler(
        self, cargo_id: int, session: Session = Depends(get_session)
    ) -> Cargos:
        registro = self.repository.buscar(session, cargo_id)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cargo não encontrado.",
            )
        return registro

    def editar(
        self,
        cargo_id: int,
        payload: CargoPayload,
        session: Session = Depends(get_session),
    ) -> Cargos:
        try:
            registro = self.repository.atualizar(
                session, cargo_id, payload.cargo
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cargo não encontrado.",
            )
        return registro

    def deletar(
        self, cargo_id: int, session: Session = Depends(get_session)
    ) -> Response:
        try:
            apagado = self.repository.deletar(session, cargo_id)
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if not apagado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cargo não encontrado.",
            )
        return Response(status_code=status.HTTP_204_NO_CONTENT)
