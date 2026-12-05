from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class Payload(BaseModel):
    model_config = ConfigDict(extra="forbid")


class ORMResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class CargoPayload(Payload):
    cargo: str


class CargoResponse(ORMResponse):
    cargo: str


class ClientePayload(Payload):
    name: str
    email: str
    documento: str


class ClienteResponse(ORMResponse):
    name: str
    email: str
    documento: str


class CompraPayload(Payload):
    item_id: int
    fornecedor_id: int
    quantidade: int
    preco: float
    total: float


class CompraResponse(ORMResponse):
    item_id: int
    fornecedor_id: int
    quantidade: int
    preco: float
    total: float


class FornecedorPayload(Payload):
    name: str
    documento: str
    email: str


class FornecedorResponse(ORMResponse):
    name: str
    documento: str
    email: str


class ItemPayload(Payload):
    nome: str
    descricao: str


class ItemResponse(ORMResponse):
    nome: str
    descricao: str


class PrecoVendaPayload(Payload):
    preco_venda: Decimal
    data_alteracao: datetime
    data_vigencia: datetime
    item_id: int


class PrecoVendaResponse(ORMResponse):
    preco_venda: Decimal
    data_alteracao: datetime
    data_vigencia: datetime
    item_id: int


class UsuarioPayload(Payload):
    name: str
    fullname: str | None = None
    cargo_id: int


class UsuarioResponse(ORMResponse):
    name: str
    fullname: str | None
    cargo_id: int


class VendaPayload(Payload):
    data_venda: datetime
    item_id: int
    quantidade: int
    user_id: int
    cliente_id: int


class VendaResponse(ORMResponse):
    data_venda: datetime
    item_id: int
    quantidade: int
    user_id: int
    cliente_id: int
