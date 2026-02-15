"""
Configuración de la aplicación
"""
from typing import Optional

# Configuración de Ollama
OLLAMA_BASE_URL: str = "http://localhost:11434"
OLLAMA_MODEL: str = "gemma3:1b"  # Modelo Gemma 3:1b

# Configuración de Base de Datos
DATABASE_URL: str = "sqlite:///./social_media.db"

