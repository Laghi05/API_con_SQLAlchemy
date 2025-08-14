from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# Ruta de la base de datos
DATABASE_URL = "sqlite:///mi_veterinaria.db"

# Creacion del motor
engine = create_engine(DATABASE_URL,
                    connect_args={"check_same_thread":False}
                    )

# Parametros para las sesiones del motor
SessionLocal = sessionmaker(autocommit=False,
                            autoflush=False,
                            bind=engine)

# Mapeador ORM
Base = declarative_base()

# Funcion para usar la sesion de la base de datos
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()