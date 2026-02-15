# Social Media Content Generation API

A RESTful API built with FastAPI for generating and managing social media content using AI. This project demonstrates modern Python web development practices, integration with large language models, and structured output generation.

## Project Overview

This API provides a complete solution for social media content management with AI-powered content generation. It offers full CRUD operations for social media posts and leverages Ollama (via LangChain) to generate structured content based on user prompts. The application uses SQLite for data persistence and implements a clean, modular architecture following separation of concerns principles.

## Main Features

- **Complete CRUD Operations**: Create, read, update, and delete social media posts through RESTful endpoints
- **AI-Powered Content Generation**: Generate social media posts using local LLM models via Ollama
- **Structured Output**: Ensures consistent JSON responses using Pydantic schemas for validation
- **Database Integration**: SQLite database with SQLModel for type-safe database operations
- **Interactive API Documentation**: Automatic OpenAPI/Swagger documentation available at `/docs`
- **Error Handling**: Comprehensive error handling with appropriate HTTP status codes
- **Type Safety**: Full type hints and Pydantic validation throughout the codebase

## Tech Stack

- **Framework**: FastAPI 0.104+
- **Database**: SQLite with SQLModel
- **AI Integration**: LangChain with Ollama (local LLM)
- **Validation**: Pydantic v2
- **Server**: Uvicorn
- **Language**: Python 3.8+

## Installation and Setup

### Prerequisites

- Python 3.8 or higher
- Ollama installed and running locally
- A compatible Ollama model downloaded (e.g., gemma3:1b, llama3.2, mistral)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Set Up Ollama

Ensure Ollama is running on your local machine:

```bash
ollama serve
```

Download a compatible model if you haven't already:

```bash
ollama pull gemma3:1b
# or
ollama pull llama3.2
```

### Step 3: Configure the Application

Edit `config.py` to match your Ollama setup:

```python
OLLAMA_BASE_URL: str = "http://localhost:11434"
OLLAMA_MODEL: str = "gemma3:1b"  # Change to your preferred model
DATABASE_URL: str = "sqlite:///./social_media.db"
```

## How to Run the Project

### Development Mode

Start the development server:

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

### Access Documentation

Once the server is running, access the interactive API documentation:

- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Usage Examples

### Generate Content with AI

Create a social media post using AI:

```bash
curl -X POST "http://localhost:8000/api/contents/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Create a professional LinkedIn post about artificial intelligence"
  }'
```

### Create a Post Manually

```bash
curl -X POST "http://localhost:8000/api/contents" \
  -H "Content-Type: application/json" \
  -d '{
    "platform": "linkedin",
    "title": "My Post Title",
    "tone": "professional",
    "content": "Post content here...",
    "hashtags": "#technology, #ai, #innovation",
    "link": "https://example.com"
  }'
```

### Retrieve All Posts

```bash
curl -X GET "http://localhost:8000/api/contents"
```

### Get a Specific Post

```bash
curl -X GET "http://localhost:8000/api/contents/1"
```

### Update a Post

```bash
curl -X PUT "http://localhost:8000/api/contents/1" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Updated Title",
    "tone": "casual"
  }'
```

### Delete a Post

```bash
curl -X DELETE "http://localhost:8000/api/contents/1"
```

## Project Structure

```
.
├── main.py                 # FastAPI application and route handlers
├── config.py               # Application configuration (Ollama, database)
├── database.py             # Database connection and session management
├── models/
│   └── database.py         # SQLModel database models
├── schemas/
│   └── schemas.py          # Pydantic schemas for request/response validation
├── services/
│   └── ai_service.py      # AI content generation service
└── requirements.txt        # Python dependencies
```

### Architecture Overview

The project follows a layered architecture:

- **Models Layer**: Database models using SQLModel for type-safe ORM operations
- **Schemas Layer**: Pydantic models for request/response validation and serialization
- **Services Layer**: Business logic, particularly AI content generation
- **API Layer**: FastAPI route handlers with dependency injection

This separation ensures maintainability, testability, and follows SOLID principles.

## API Endpoints

### Content Management

- `GET /api/contents` - Retrieve all social media posts
- `GET /api/contents/{id}` - Get a specific post by ID
- `POST /api/contents` - Create a new post manually
- `PUT /api/contents/{id}` - Update an existing post
- `DELETE /api/contents/{id}` - Delete a post

### AI Generation

- `POST /api/contents/generate` - Generate a new post using AI based on a prompt

## Future Improvements

- **Authentication and Authorization**: Implement user authentication and role-based access control
- **Multiple LLM Providers**: Support for OpenAI, Anthropic, and other LLM providers
- **Content Templates**: Pre-defined templates for different social media platforms
- **Batch Operations**: Support for generating multiple posts in a single request
- **Content Scheduling**: Add functionality to schedule posts for future publication
- **Analytics Integration**: Track post performance and engagement metrics
- **Image Generation**: Integrate image generation capabilities for visual content
- **Database Migration**: Implement Alembic for database migrations
- **Unit and Integration Tests**: Comprehensive test coverage
- **Docker Support**: Containerize the application for easier deployment
- **Environment Variables**: Move configuration to environment variables for better security
- **Rate Limiting**: Implement rate limiting to prevent API abuse
- **Caching**: Add Redis caching for frequently accessed content
- **Logging**: Implement structured logging with appropriate log levels

## Technical Highlights

This project demonstrates several important software engineering practices:

- **Type Safety**: Extensive use of Python type hints and Pydantic for runtime validation
- **Dependency Injection**: FastAPI's dependency injection system for database sessions
- **Error Handling**: Proper HTTP status codes and error messages
- **Code Organization**: Modular structure with clear separation of concerns
- **API Design**: RESTful principles with intuitive endpoint naming and structure
- **Documentation**: Automatic API documentation generation with OpenAPI
- **AI Integration**: Practical implementation of LLM integration with structured outputs

## License

This project is developed for educational purposes as part of an academic assignment.
