from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .declarative_base import Base
from .fornecedores import Fornecedor
from .itens import Item


class Compras(Base):
    __tablename__ = "compras"

    id: Mapped[int] = mapped_column(primary_key=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("itens.id"))
    fornecedor_id: Mapped[int] = mapped_column(ForeignKey("fornecedores.id"))
    quantidade: Mapped[int] = mapped_column()
    preco: Mapped[float] = mapped_column()
    total: Mapped[float] = mapped_column()

    item: Mapped["Item"] = relationship(back_populates="compras")
    fornecedor: Mapped["Fornecedor"] = relationship(back_populates="compras")
