from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .declarative_base import Base
from .itens import Item


class PrecoVenda(Base):
    __tablename__ = "precos_venda"

    id: Mapped[int] = mapped_column(primary_key=True)
    preco_venda: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    data_alteracao: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    data_vigencia: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )
    item_id: Mapped[int] = mapped_column(ForeignKey("itens.id"), nullable=False)

    item: Mapped["Item"] = relationship(back_populates="precos_venda")