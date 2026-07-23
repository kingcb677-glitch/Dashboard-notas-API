from typing import Optional
from sqlmodel import Field, SQLModel

#Tabla 'Nota' en la base de datos
class Nota(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    titulo: str
    contenido: str
    categoria: str  # <-- Nuevo campo
    
