"""
Configuración y utilidades de base de datos
"""
from sqlmodel import SQLModel, create_engine, Session
from contextlib import contextmanager
from config import DATABASE_URL

# Crear el engine de SQLite
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False})


def init_db():
    """
    Inicializa la base de datos creando todas las tablas
    """
    SQLModel.metadata.create_all(engine)


@contextmanager
def get_session():
    """
    Context manager para obtener sesiones de base de datos
    """
    with Session(engine) as session:
        yield session

