from fastapi import APIRouter, HTTPException, Path
from fastapi import Depends
from app.config import SessionLocal, get_db
from sqlalchemy.orm import Session
from app.schemas import ClienteSchema, Response, ClienteSchema

from app import crud

# Conjunto de rutas agrupadas
router = APIRouter()

# Rutas
@router.post("/create", response_model=Response[ClienteSchema])
async def create_cliente_service(request: ClienteSchema, db:Session = Depends(get_db)):
    crud.create_cliente(db, cliente=request)
    _cliente = crud.create_cliente(db, cliente=request)
    
    return Response(
        status="Ok",
        code=200,
        message="Cliente creado",
        result=_cliente
    )
    
@router.get("/", response_model=Response[list[ClienteSchema]])
async def get_clientes(skip: int=0, limit: int=100, db:Session = Depends(get_db)):
    _clientes = crud.get_cliente(db, skip, limit)
    return Response (
        status="Ok",
        code=200,
        message="Consulta de clientes exitosa",
        result=_clientes
    )