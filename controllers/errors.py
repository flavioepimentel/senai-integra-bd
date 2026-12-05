from typing import NoReturn

from fastapi import HTTPException, status
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session


class ControllerErrors:
    @staticmethod
    def raise_integrity_conflict(
        session: Session, error: IntegrityError
    ) -> NoReturn:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A operação viola uma restrição do banco de dados.",
        ) from error
