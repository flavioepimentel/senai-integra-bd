from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from .declarative_base import Base

if TYPE_CHECKING:
    from .vendas import Vendas


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column()
    documento: Mapped[str] = mapped_column()

    vendas: Mapped[list["Vendas"]] = relationship(back_populates="cliente")
