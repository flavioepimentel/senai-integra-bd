from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import get_session
from models.preco_venda import PrecoVenda
from repositories.preco_venda import PrecoVendaRepository
from schemas import PrecoVendaPayload, PrecoVendaResponse

from .errors import ControllerErrors


class PrecoVendaController:
    def __init__(self) -> None:
        self.repository = PrecoVendaRepository()
        self.router = APIRouter(prefix="/precos_venda", tags=["precos_venda"])
        self.router.add_api_route(
            "", self.criar, methods=["POST"],
            response_model=PrecoVendaResponse,
            status_code=status.HTTP_201_CREATED,
        )
        self.router.add_api_route(
            "", self.listar, methods=["GET"],
            response_model=list[PrecoVendaResponse],
        )
        self.router.add_api_route(
            "/{preco_venda_id}", self.ler, methods=["GET"],
            response_model=PrecoVendaResponse,
        )
        self.router.add_api_route(
            "/{preco_venda_id}", self.editar, methods=["PUT"],
            response_model=PrecoVendaResponse,
        )
        self.router.add_api_route(
            "/{preco_venda_id}", self.deletar, methods=["DELETE"],
            status_code=status.HTTP_204_NO_CONTENT,
        )

    def criar(
        self,
        payload: PrecoVendaPayload,
        session: Session = Depends(get_session),
    ) -> PrecoVenda:
        try:
            return self.repository.criar(
                session,
                payload.preco_venda,
                payload.data_alteracao,
                payload.data_vigencia,
                payload.item_id,
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)

    def listar(
        self, session: Session = Depends(get_session)
    ) -> list[PrecoVenda]:
        return self.repository.listar(session)

    def ler(
        self, preco_venda_id: int, session: Session = Depends(get_session)
    ) -> PrecoVenda:
        registro = self.repository.buscar(session, preco_venda_id)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Preço de venda não encontrado.",
            )
        return registro

    def editar(
        self,
        preco_venda_id: int,
        payload: PrecoVendaPayload,
        session: Session = Depends(get_session),
    ) -> PrecoVenda:
        try:
            registro = self.repository.atualizar(
                session,
                preco_venda_id,
                payload.preco_venda,
                payload.data_alteracao,
                payload.data_vigencia,
                payload.item_id,
            )
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if registro is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Preço de venda não encontrado.",
            )
        return registro

    def deletar(
        self, preco_venda_id: int, session: Session = Depends(get_session)
    ) -> Response:
        try:
            apagado = self.repository.deletar(session, preco_venda_id)
        except IntegrityError as error:
            ControllerErrors.raise_integrity_conflict(session, error)
        if not apagado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Preço de venda não encontrado.",
            )
        return Response(status_code=status.HTTP_204_NO_CONTENT)
