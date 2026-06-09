from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Peticion(BaseModel):
    texto: str

@app.get("/")
def root():
    return {"message": "Agente Nurgalord funcionando!"}

@app.post("/run")
def run(peticion: Peticion):
    return {"success": True, "resultado": f"Procesado: {peticion.texto}"}
