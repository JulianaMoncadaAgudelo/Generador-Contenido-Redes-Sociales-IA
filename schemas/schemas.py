"""
Schemas Pydantic para validación de request/response
"""
from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class SocialMediaPostSchema(BaseModel):
    """
    Schema para representar un post de red social (response)
    """
    id: int
    platform: str
    title: str
    tone: str
    content: str
    hashtags: str
    link: str
    created_at: datetime

    class Config:
        from_attributes = True


class SocialMediaPostsSchema(BaseModel):
    """
    Schema para lista de posts
    """
    social_media_posts: List[SocialMediaPostSchema]


class SocialMediaPostCreate(BaseModel):
    """
    Schema para crear un nuevo post (sin id ni created_at)
    """
    platform: str = Field(description="Plataforma: linkedin, x, instagram")
    title: str = Field(description="Título del post")
    tone: str = Field(description="Tono del post")
    content: str = Field(description="Contenido del post")
    hashtags: str = Field(description="Hashtags separados por comas")
    link: str = Field(description="Enlace a un recurso relevante")


class SocialMediaPostUpdate(BaseModel):
    """
    Schema para actualizar un post (todos los campos opcionales)
    """
    platform: Optional[str] = Field(None, description="Plataforma: linkedin, x, instagram")
    title: Optional[str] = Field(None, description="Título del post")
    tone: Optional[str] = Field(None, description="Tono del post")
    content: Optional[str] = Field(None, description="Contenido del post")
    hashtags: Optional[str] = Field(None, description="Hashtags separados por comas")
    link: Optional[str] = Field(None, description="Enlace a un recurso relevante")


class SocialMediaPostGenerated(BaseModel):
    """
    Schema para posts generados por IA (sin id ni created_at)
    """
    platform: str
    title: str
    tone: str
    content: str
    hashtags: str
    link: str


class ContentGenerateRequest(BaseModel):
    """
    Schema para el endpoint de generación con IA
    """
    prompt: str = Field(description="Prompt para generar el contenido del post")

