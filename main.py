"""
API REST FastAPI para generación de contenidos para redes sociales usando IA
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import JSONResponse
from sqlmodel import Session, select
from contextlib import asynccontextmanager

from models.database import SocialMediaPost
from schemas.schemas import (
    SocialMediaPostSchema,
    SocialMediaPostsSchema,
    SocialMediaPostCreate,
    SocialMediaPostUpdate,
    ContentGenerateRequest,
    SocialMediaPostGenerated
)
from database import get_session, init_db
from services.ai_service import generate_social_media_post
from datetime import datetime


# Lifespan event handler para inicializar la base de datos
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_db()
    yield
    # Shutdown (si es necesario)


# Crear la aplicación FastAPI
app = FastAPI(
    title="API REST para Generación de Contenidos con IA",
    description="API para generar y gestionar posts de redes sociales usando Ollama",
    version="1.0.0",
    lifespan=lifespan
)


# Dependency para obtener sesión de BD
def get_db():
    with get_session() as session:
        yield session


# ==================== ENDPOINTS CRUD ====================

@app.get("/api/contents", response_model=SocialMediaPostsSchema, tags=["Contenidos"])
def get_all_contents(db: Session = Depends(get_db)):
    """
    Obtiene todos los posts de redes sociales
    """
    statement = select(SocialMediaPost)
    posts = db.exec(statement).all()
    return SocialMediaPostsSchema(social_media_posts=posts)


@app.get("/api/contents/{id}", response_model=SocialMediaPostSchema, tags=["Contenidos"])
def get_content_by_id(id: int, db: Session = Depends(get_db)):
    """
    Obtiene un post por su ID
    """
    post = db.get(SocialMediaPost, id)
    if not post:
        raise HTTPException(status_code=404, detail=f"Post con ID {id} no encontrado")
    return post


@app.post("/api/contents", response_model=SocialMediaPostSchema, tags=["Contenidos"])
def create_content(post_data: SocialMediaPostCreate, db: Session = Depends(get_db)):
    """
    Crea un nuevo post directamente desde JSON
    """
    new_post = SocialMediaPost(
        platform=post_data.platform,
        title=post_data.title,
        tone=post_data.tone,
        content=post_data.content,
        hashtags=post_data.hashtags,
        link=post_data.link,
        created_at=datetime.now()
    )
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


@app.put("/api/contents/{id}", response_model=SocialMediaPostSchema, tags=["Contenidos"])
def update_content(id: int, post_data: SocialMediaPostUpdate, db: Session = Depends(get_db)):
    """
    Actualiza un post existente
    """
    post = db.get(SocialMediaPost, id)
    if not post:
        raise HTTPException(status_code=404, detail=f"Post con ID {id} no encontrado")
    
    # Actualizar solo los campos proporcionados
    update_data = post_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(post, field, value)
    
    db.add(post)
    db.commit()
    db.refresh(post)
    return post


@app.delete("/api/contents/{id}", tags=["Contenidos"])
def delete_content(id: int, db: Session = Depends(get_db)):
    """
    Elimina un post por su ID
    """
    post = db.get(SocialMediaPost, id)
    if not post:
        raise HTTPException(status_code=404, detail=f"Post con ID {id} no encontrado")
    
    db.delete(post)
    db.commit()
    return JSONResponse(
        status_code=200,
        content={"message": f"Post con ID {id} eliminado exitosamente"}
    )


# ==================== ENDPOINT DE GENERACIÓN CON IA ====================

@app.post("/api/contents/generate", response_model=SocialMediaPostSchema, tags=["Generación IA"])
def generate_content(request: ContentGenerateRequest, db: Session = Depends(get_db)):
    """
    Genera un nuevo post usando IA basado en un prompt
    """
    try:
        # Generar el post usando el servicio de IA
        generated_post: SocialMediaPostGenerated = generate_social_media_post(request.prompt)
        
        # Convertir el schema generado a modelo de BD y guardarlo
        new_post = SocialMediaPost(
            platform=generated_post.platform,
            title=generated_post.title,
            tone=generated_post.tone,
            content=generated_post.content,
            hashtags=generated_post.hashtags,
            link=generated_post.link,
            created_at=datetime.now()
        )
        
        db.add(new_post)
        db.commit()
        db.refresh(new_post)
        
        return new_post
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al generar contenido con IA: {str(e)}"
        )


@app.get("/", tags=["Root"])
def root():
    """
    Endpoint raíz con información de la API
    """
    return {
        "message": "API REST para Generación de Contenidos con IA",
        "docs": "/docs",
        "redoc": "/redoc"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

