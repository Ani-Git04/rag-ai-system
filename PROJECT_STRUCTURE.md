# Project Structure Overview

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      User Interface                          │
│                    (Web UI / API)                            │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI App (app.py)                      │
│              - REST API Endpoints                            │
│              - Request/Response Handling                     │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              Document Manager (document_manager.py)          │
│         - Coordinates all components                         │
│         - Main interface for document operations             │
└──────┬───────────────┬───────────────┬──────────────────────┘
       │               │               │
       ▼               ▼               ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│   Loaders   │ │  Processor  │ │ RAG Pipeline│
│             │ │             │ │             │
│ - Text      │ │ - Chunking  │ │ - Summary   │
│ - PDF       │ │ - Processing│ │ - Q&A       │
│ - Web       │ │             │ │ - Questions │
│ - YouTube   │ │             │ │             │
└──────┬──────┘ └──────┬──────┘ └──────┬──────┘
       │               │               │
       └───────┬───────┴───────────────┘
               │
               ▼
       ┌───────────────┐
       │ Vector Store  │
       │  (ChromaDB)   │
       │               │
       │ - Embeddings  │
       │ - Search      │
       │ - Storage     │
       └───────────────┘
```

## Data Flow

1. **Document Input** → User provides source (text, PDF, URL, YouTube)
2. **Loading** → Appropriate loader extracts content
3. **Processing** → Content is chunked into smaller pieces
4. **Embedding** → Chunks are converted to vector embeddings
5. **Storage** → Embeddings stored in ChromaDB
6. **Query** → User asks question or requests summary
7. **Retrieval** → Relevant chunks retrieved using similarity search
8. **Generation** → LLM generates answer/summary using retrieved context

## Component Details

### Loaders (`src/loaders/`)
- **BaseLoader**: Abstract base class for all loaders
- **TextLoader**: Handles plain text input
- **PDFLoader**: Extracts text from PDF files
- **WebLoader**: Scrapes and extracts content from web pages
- **YouTubeLoader**: Fetches transcripts from YouTube videos

### Processor (`src/processor.py`)
- Chunks documents into smaller pieces
- Maintains overlap between chunks for context
- Attaches metadata to each chunk

### Vector Store (`src/vector_store.py`)
- Uses ChromaDB for persistent storage
- Uses Sentence Transformers for embeddings
- Provides similarity search functionality

### RAG Pipeline (`src/rag_pipeline.py`)
- Integrates with Hugging Face models
- Generates summaries in bullet format
- Answers questions using retrieved context
- Generates relevant questions about content

### Document Manager (`src/document_manager.py`)
- Main orchestrator for all operations
- Manages document lifecycle
- Provides high-level API for document operations

## Configuration

All configuration is centralized in `config.py`:
- Model selection and parameters
- Chunking settings
- Vector database path
- API settings

## Extensibility

The system is designed to be easily extensible:

1. **Add new loaders**: Inherit from `BaseLoader` and implement required methods
2. **Change models**: Update `AVAILABLE_MODELS` in `config.py`
3. **Modify chunking**: Adjust `CHUNK_SIZE` and `CHUNK_OVERLAP` in `config.py`
4. **Add features**: Extend `RAGPipeline` or `DocumentManager` classes

