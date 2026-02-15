"""
Servicio de generación de contenido con IA usando Ollama y LangChain
"""
from langchain_community.chat_models import ChatOllama
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate
from schemas.schemas import SocialMediaPostGenerated
from config import OLLAMA_BASE_URL, OLLAMA_MODEL
import json
import re


def generate_social_media_post(prompt: str) -> SocialMediaPostGenerated:
    """
    Genera un post de red social usando Ollama y LangChain con salida estructurada
    
    Args:
        prompt: El prompt del usuario para generar el contenido
        
    Returns:
        SocialMediaPostGenerated: Post generado y validado
        
    Raises:
        Exception: Si hay error al conectar con Ollama o generar el contenido
    """
    try:
        # Inicializar el modelo de Ollama
        llm = ChatOllama(
            base_url=OLLAMA_BASE_URL,
            model=OLLAMA_MODEL,
            temperature=0.7,
        )
        
        # Para modelos pequeños como gemma3:1b, usamos un prompt más simple y directo
        # sin el PydanticOutputParser que puede confundir al modelo
        
        prompt_template = ChatPromptTemplate.from_messages([
            ("system", """Eres un experto en marketing digital. Genera posts para redes sociales.

IMPORTANTE: Responde SOLO con un JSON valido con estos campos exactos:
{{"platform": "linkedin" o "x" o "instagram", "title": "titulo del post", "tone": "profesional" o "casual" o "inspirador", "content": "contenido completo del post", "hashtags": "hashtag1, hashtag2, hashtag3", "link": "https://ejemplo.com/recurso"}}

NO uses markdown. NO uses bloques de codigo. SOLO el JSON puro."""),
            ("human", "Crea un post sobre: {user_prompt}")
        ])
        
        # Formatear el prompt
        formatted_prompt = prompt_template.format_messages(
            user_prompt=prompt
        )
        
        # Generar la respuesta
        response = llm.invoke(formatted_prompt)
        
        # Parsear la respuesta
        # LangChain puede retornar el contenido en diferentes formatos
        content = response.content if hasattr(response, 'content') else str(response)
        
        # Debug: mostrar contenido recibido (primeros 500 caracteres)
        # print(f"DEBUG - Contenido recibido: {content[:500]}")
        
        # Intentar parsear directamente
        try:
            parsed_output = output_parser.parse(content)
            return parsed_output
        except Exception as parse_error:
            # Si falla el parsing directo, intentar extraer JSON del contenido
            # Algunos modelos pueden incluir markdown o texto adicional
            
            # Buscar JSON en el contenido (puede estar entre ```json o solo {})
            json_patterns = [
                r'```json\s*(\{.*?\})\s*```',  # JSON en bloque de código
                r'```\s*(\{.*?\})\s*```',      # JSON en bloque sin especificar
                r'(\{.*?\})',                   # Cualquier JSON
            ]
            
            json_data = None
            for pattern in json_patterns:
                json_match = re.search(pattern, content, re.DOTALL)
                if json_match:
                    try:
                        json_str = json_match.group(1) if json_match.groups() else json_match.group(0)
                        json_data = json.loads(json_str)
                        break
                    except json.JSONDecodeError:
                        continue
            
            if json_data:
                # Normalizar datos: convertir hashtags de lista a string si es necesario
                if 'hashtags' in json_data and isinstance(json_data['hashtags'], list):
                    json_data['hashtags'] = ', '.join(json_data['hashtags'])
                
                # Validar y crear el schema
                try:
                    return SocialMediaPostGenerated(**json_data)
                except Exception as validation_error:
                    # Si falta algún campo, intentar completar con valores por defecto
                    # o generar un error más descriptivo
                    raise ValueError(
                        f"El JSON generado no tiene todos los campos requeridos. "
                        f"Campos recibidos: {list(json_data.keys())}. "
                        f"Error: {str(validation_error)}. "
                        f"Contenido original: {content[:500]}"
                    ) from validation_error
            else:
                raise ValueError(
                    f"No se pudo extraer JSON válido de la respuesta del modelo. "
                    f"Contenido recibido: {content[:1000]}"
                ) from parse_error
                
    except Exception as e:
        raise Exception(f"Error al generar contenido con IA: {str(e)}") from e

