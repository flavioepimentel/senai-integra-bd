from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .declarative_base import Base

if TYPE_CHECKING:
    from .usuarios import User


class Cargos(Base):
    __tablename__ = "cargos"

    id: Mapped[int] = mapped_column(primary_key=True)
    cargo: Mapped[str] = mapped_column(String(255))

    usuarios: Mapped[list["User"]] = relationship(back_populates="cargo")
