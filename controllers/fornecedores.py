from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_session
from models.fornecedores import Fornecedor
from repositories.fornecedores import FornecedoresRepository
from schemas import FornecedorPayload, FornecedorResponse

from .errors import ControllerErrors


class FornecedoresController:
    def __init__(self) -> None:
        self.repository = FornecedoresRepository()
        self.router = APIRouter(prefix="/fornecedores", tags=["fornecedores"])
        self.router.add_api_route(
            "", self.criar, methods=["POST"],
            response_model=FornecedorResponse,
            status_code=status.HTTP_201_CREATED,
        )
        self.router.add_api_route(
            "", self.listar, methods=["GET"],
            response_model=list[FornecedorResponse],
        )
        self.router.add_api_route(
            "/{fornecedor_id}", self.ler, methods=["GET"],
            response_model=FornecedorResponse,
        )
        self.router.add_api_route(
            "/{fornecedor_id}", self.editar, methods=["PUT"],
            response_model=FornecedorResponse,
        )
        self.router.add_api_route(
            "/{fornecedor_id}", self.deletar, methods=["DELETE"],
            status_code=status.HTTP_204_NO_CONTENT,
        )

    def criar(
        self,
        payload: FornecedorPayload,
        session: Session = Depends(get_session),
    ) -> Fornecedor:
        try:
            return self.repository.criar(
                session, payload.name, payload.documento, payload.email
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)

    def listar(
        self, session: Session = Depends(get_session)
    ) -> list[Fornecedor]:
        return self.repository.listar(session)

    def ler(
        self, fornecedor_id: int, session: Session = Depends(get_session)
    ) -> Fornecedor:
        registro = self.repository.buscar(session, fornecedor_id)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Fornecedor não encontrado.",
            )
        return registro

    def editar(
        self,
        fornecedor_id: int,
        payload: FornecedorPayload,
        session: Session = Depends(get_session),
    ) -> Fornecedor:
        try:
            registro = self.repository.atualizar(
                session,
                fornecedor_id,
                payload.name,
                payload.documento,
                payload.email,
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Fornecedor não encontrado.",
            )
        return registro

    def deletar(
        self, fornecedor_id: int, session: Session = Depends(get_session)
    ) -> Response:
        try:
            apagado = self.repository.deletar(session, fornecedor_id)
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if not apagado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Fornecedor não encontrado.",
            )
        return Response(status_code=status.HTTP_204_NO_CONTENT)
