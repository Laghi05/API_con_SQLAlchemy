from sqlalchemy.orm import Session
from app.models import Cliente
from app.schemas import ClienteSchema

# Funcion para obtener todos los clientes
def get_cliente(db:Session, skip:int=0, limit:int=100):
    return db.query(Cliente).offset(skip).limit(limit).all()

# Funcion para buscar cliente por cedula
def get_cliente_por_cedula(db:Session, cedula:int):
    return db.query(Cliente).filter(Cliente.cedula == cedula).first()

# Funcion para crear un cliente
def create_cliente(db:Session, cliente:ClienteSchema):
    _cliente = Cliente(
        cedula = cliente.cedula,
        nombre = cliente.nombre,
        apellido = cliente.apellido,
        sexo = cliente.sexo,
        telefono = cliente.telefono,
        correo = cliente.correo
    )
    db.add(_cliente)
    db.commit()
    db.refresh(_cliente)
    return _cliente