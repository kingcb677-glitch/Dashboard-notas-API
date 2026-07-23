from sqlmodel import SQLModel, Session, create_engine
#1. Definimos la ruta del archivo de la base de datos local
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

#2. Creamos el motor de conexión (engine)
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

#3. Función para crear todas las tablas definidas en los modelos
def create_db_and_tables():
   SQLModel.metadata.create_all(engine)
   
#4. Función generadora de sesiones (Inyección de dependencias)
def get_session():
    with Session(engine) as session:
        yield session
        
         
