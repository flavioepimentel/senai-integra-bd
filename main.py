from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from controllers import (
    CargosController,
    ClientesController,
    ComprasController,
    FornecedoresController,
    ItensController,
    PrecoVendaController,
    UsuariosController,
    VendasController,
)
from database import engine
from fastapi import FastAPI
from models import Base


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncGenerator[None, None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(lifespan=lifespan)

controllers = (
    CargosController(),
    ClientesController(),
    ComprasController(),
    FornecedoresController(),
    ItensController(),
    PrecoVendaController(),
    UsuariosController(),
    VendasController(),
)

for controller in controllers:
    app.include_router(controller.router, prefix="/api")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"Hello": "World"}
