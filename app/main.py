from fastapi import FastAPI
import uvicorn
import app.models as model
from app.config import engine
from app.config import get_db
from app.routes import router as router_crud

# El motor mapea y crea la base de datos
model.Base.metadata.create_all(bind=engine)

# Crear aplicacion
app = FastAPI()

# Ruta raiz
@app.get("/")
def hello_world_check():
    return {
        "msg":"Hola Mundo"
    }

app.include_router(router=router_crud, tags=["CRUD"], prefix="/clientes")

# Correr la app si es el archivo principal
if __name__ == "__main__":
    uvicorn.run("entrypoint:app",
                host="localhost",
                reload=True)