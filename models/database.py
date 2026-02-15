"""
Modelos de base de datos usando SQLModel
"""
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field


class SocialMediaPost(SQLModel, table=True):
    """
    Modelo de base de datos para posts de redes sociales
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    platform: str = Field(description="Plataforma: linkedin, x, instagram")
    title: str = Field(description="Título del post")
    tone: str = Field(description="Tono del post: profesional, casual, inspirador, etc.")
    content: str = Field(description="Contenido del post")
    hashtags: str = Field(description="Hashtags separados por comas")
    link: str = Field(description="Enlace a un recurso relevante")
    created_at: datetime = Field(default_factory=datetime.now, description="Fecha de creación")

