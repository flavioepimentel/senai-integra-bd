from typing import TYPE_CHECKING
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .declarative_base import Base

if TYPE_CHECKING:
    from .compras import Compras


class Fornecedor(Base):
    __tablename__ = "fornecedores"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column()
    documento: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column()

    compras: Mapped[list["Compras"]] = relationship(
        back_populates="fornecedor")
