from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey
from app.config import Base

class Cliente(Base):
    __tablename__ = "Clientes"
    
    cedula = Column(String(13), primary_key=True)
    nombre = Column(String(20))
    apellido = Column(String(20))
    sexo = Column(String(1))
    telefono = Column(String(10))
    correo = Column(String(40))
    
class Doctor(Base):
    __tablename__ = "Doctores"
    
    cedula = Column(String(13), primary_key=True)
    nombre = Column(String(20))
    apellido = Column(String(20))
    sexo = Column(String(1))
    telefono = Column(String(10))
    correo = Column(String(40))

class Mascota(Base):
    __tablename__ = "Mascotas"
    
    mascotaId = Column(Integer, primary_key=True)
    cedulaCliente = Column(String(13), ForeignKey('Clientes.cedula'))
    nombre = Column(String(20))
    especie = Column(String(20))
    raza = Column(String(20))
    sexo = Column(String(1))
    anioNacimiento = Column(Integer)
    
class Consulta(Base):
    __tablename__ = "Consultas"
    
    consultaID = Column(Integer, primary_key=True)
    mascotaID = Column(Integer, ForeignKey('Mascotas.mascotaId'))
    cedulaCliente = Column(String(13), ForeignKey('Clientes.cedula'))
    cedulaDoctor = Column(String(13), ForeignKey('Doctores.cedula'))
    fechaConsulta = Column(Date)
    precioConsulta = Column(Float)
    