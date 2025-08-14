from typing import List, Optional, Generic, TypeVar
from pydantic import BaseModel, Field
from pydantic.generics import GenericModel

# Variable de tipo cualquiera
T = TypeVar("T")

# Creacion de esquema
class ClienteSchema(BaseModel):
    cedula: str
    nombre: Optional[str] = None
    apellido: Optional[str] = None
    sexo: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[str] = None
    
    class Config:
        orm_mode=True
        schema_extra = {
            "Ejemplo":
                {
                    "cedula": "123-4567891-0",
                    "nombre": "nombre del cliente",
                    "apellido": "apellido del cliente",
                    "sexo": "M",
                    "telefono": "1234567890",
                    "correo": "cliente@gmail.com"
                }
        }
        
# Esquema de respuesta
class Response(GenericModel, Generic[T]):
    code: int
    status: str
    message: str
    result: Optional[T] = None