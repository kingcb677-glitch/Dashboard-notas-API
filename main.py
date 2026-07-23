import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from typing import List
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session, select

# Importamos las herramientas de nuestros propios archivos
from database import create_db_and_tables, get_session
from models import Nota
app = FastAPI(title="Notas API - Proyecto Base")

#Permitir que el frontend se comunique con la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Se ejecuta al encender el servidor para asegurar que la BD existe
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# 1. CREAR una nota (POST)
@app.post("/notas/", response_model=Nota)
def crear_nota(nota: Nota, session: Session = Depends(get_session)):
    session.add(nota)
    session.commit()
    session.refresh(nota)
    return nota

# 2. LEER TODAS las notas (GET) - Ahora con filtro opcional por categoría
@app.get("/notas/", response_model=List[Nota])
def obtener_notas(categoria: str | None = None, session: Session = Depends(get_session)):
    query = select(Nota)
    if categoria:
        query = query.where(Nota.categoria == categoria)
        
    notas = session.exec(query).all()
    return notas

# 3. LEER UNA sola nota por ID (GET)
@app.get("/notas/{nota_id}", response_model=Nota)
def obtener_nota_por_id(nota_id: int, session: Session = Depends(get_session)):
    nota = session.get(Nota, nota_id)
    if not nota:
        raise HTTPException(status_code=404, detail="La nota solicitada no existe")
    return nota

# 4. ELIMINAR una nota (DELETE)
@app.delete("/notas/{nota_id}")
def eliminar_nota(nota_id: int, session: Session = Depends(get_session)):
    nota = session.get(Nota, nota_id)
    if not nota:
        raise HTTPException(status_code=404, detail="La nota no existe")
    session.delete(nota)
    session.commit()
    return {"mensaje": f"Nota {nota_id} eliminada con éxito"}
