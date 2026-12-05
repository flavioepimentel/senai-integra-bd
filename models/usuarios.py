from typing import TYPE_CHECKING, Optional

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .cargos import Cargos
from .declarative_base import Base

if TYPE_CHECKING:
    from .vendas import Vendas


class User(Base):
    __tablename__ = "user_account"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(30))
    fullname: Mapped[Optional[str]]
    cargo_id: Mapped[int] = mapped_column(ForeignKey("cargos.id"))

    cargo: Mapped["Cargos"] = relationship(back_populates="usuarios")
    vendas: Mapped[list["Vendas"]] = relationship(back_populates="user")

    def __repr__(self) -> str:
        return f"User(id={self.id!r}, name={self.name!r}, fullname={self.fullname!r})"
