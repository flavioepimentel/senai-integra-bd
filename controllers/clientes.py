from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_session
from models.clientes import Cliente
from repositories.clientes import ClientesRepository
from schemas import ClientePayload, ClienteResponse

from .errors import ControllerErrors


class ClientesController:
    def __init__(self) -> None:
        self.repository = ClientesRepository()
        self.router = APIRouter(prefix="/clientes", tags=["clientes"])
        self.router.add_api_route(
            "", self.criar, methods=["POST"], response_model=ClienteResponse,
            status_code=status.HTTP_201_CREATED,
        )
        self.router.add_api_route(
            "", self.listar, methods=["GET"],
            response_model=list[ClienteResponse],
        )
        self.router.add_api_route(
            "/{cliente_id}", self.ler, methods=["GET"],
            response_model=ClienteResponse,
        )
        self.router.add_api_route(
            "/{cliente_id}", self.editar, methods=["PUT"],
            response_model=ClienteResponse,
        )
        self.router.add_api_route(
            "/{cliente_id}", self.deletar, methods=["DELETE"],
            status_code=status.HTTP_204_NO_CONTENT,
        )

    def criar(
        self, payload: ClientePayload, session: Session = Depends(get_session)
    ) -> Cliente:
        try:
            return self.repository.criar(
                session, payload.name, payload.email, payload.documento
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)

    def listar(self, session: Session = Depends(get_session)) -> list[Cliente]:
        return self.repository.listar(session)

    def ler(
        self, cliente_id: int, session: Session = Depends(get_session)
    ) -> Cliente:
        registro = self.repository.buscar(session, cliente_id)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente não encontrado.",
            )
        return registro

    def editar(
        self,
        cliente_id: int,
        payload: ClientePayload,
        session: Session = Depends(get_session),
    ) -> Cliente:
        try:
            registro = self.repository.atualizar(
                session,
                cliente_id,
                payload.name,
                payload.email,
                payload.documento,
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente não encontrado.",
            )
        return registro

    def deletar(
        self, cliente_id: int, session: Session = Depends(get_session)
    ) -> Response:
        try:
            apagado = self.repository.deletar(session, cliente_id)
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if not apagado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Cliente não encontrado.",
            )
        return Response(status_code=status.HTTP_204_NO_CONTENT)
