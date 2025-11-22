# RAG AI System

A comprehensive Retrieval-Augmented Generation (RAG) system that can process various types of content (articles, videos, text, papers, web links) and generate summaries and Q&A using free Hugging Face LLMs.

## Features

- 📄 **Multiple Input Types**: Support for text, PDFs, web pages, and YouTube videos
- 🤖 **Flexible LLM Models**: Choose from various free Hugging Face models
- 📋 **Summary Generation**: Generate bullet-point summaries of content
- ❓ **Question Answering**: Ask questions and get answers based on the content
- 🔍 **Question Generation**: Automatically generate relevant questions about the content
- 💾 **Vector Storage**: Efficient document storage and retrieval using ChromaDB

## Project Structure

```
RAG/
├── src/
│   ├── __init__.py
│   ├── loaders/
│   │   ├── __init__.py
│   │   ├── base_loader.py      # Base class for loaders
│   │   ├── text_loader.py      # Plain text loader
│   │   ├── pdf_loader.py       # PDF document loader
│   │   ├── web_loader.py       # Web page/article loader
│   │   └── youtube_loader.py   # YouTube video transcript loader
│   ├── processor.py            # Document chunking and processing
│   ├── vector_store.py         # Vector database management
│   ├── rag_pipeline.py         # RAG pipeline with LLM integration
│   └── document_manager.py     # Main document management system
├── app.py                      # FastAPI application
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
└── README.md                   # This file
```

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd RAG
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables (optional):**
   ```bash
   cp .env.example .env
   # Edit .env and add your Hugging Face token if needed
   ```

## Quick Start

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the server:**
   ```bash
   python app.py
   # OR
   python run.py
   ```

3. **Open your browser:**
   Navigate to `http://localhost:8000`

## Usage

### Starting the Server

```bash
python app.py
# OR use the run script
python run.py
```

The server will start on `http://localhost:8000`

### Using the Web Interface

1. Open your browser and navigate to `http://localhost:8000`
2. Add documents using the "Add Document" section:
   - **Text**: Paste any text directly
   - **PDF**: Provide the path to a PDF file (e.g., `/path/to/document.pdf`)
   - **Web URL**: Enter any web page URL (e.g., `https://example.com/article`)
   - **YouTube**: Enter YouTube URL or video ID (e.g., `https://www.youtube.com/watch?v=VIDEO_ID`)

3. **Change Model**: Select a different Hugging Face model from the dropdown

4. **Generate Summary**: Click to generate a bullet-point summary of all added documents

5. **Ask Questions**: Enter a question and get answers based on the stored documents

6. **Generate Questions**: Automatically generate relevant questions about the content

### Using the API

#### Add a Document
```bash
curl -X POST "http://localhost:8000/api/add-document" \
  -H "Content-Type: application/json" \
  -d '{"source": "https://example.com/article"}'
```

#### Generate Summary
```bash
curl -X POST "http://localhost:8000/api/summary" \
  -H "Content-Type: application/json" \
  -d '{}'
```

#### Ask a Question
```bash
curl -X POST "http://localhost:8000/api/answer" \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main topic?"}'
```

#### Generate Questions
```bash
curl -X POST "http://localhost:8000/api/generate-questions" \
  -H "Content-Type: application/json" \
  -d '{"num_questions": 5}'
```

#### Change Model
```bash
curl -X POST "http://localhost:8000/api/change-model" \
  -H "Content-Type: application/json" \
  -d '{"model_key": "flan-t5-base"}'
```

## Available Models

The system supports various free Hugging Face models:

- **DialoGPT** (small, medium, large) - Conversational models
- **Flan-T5** (small, base, large) - Instruction-following models
- **Mistral-7B** - High-performance instruction model
- **Zephyr-7B** - Fine-tuned conversational model

You can modify the `AVAILABLE_MODELS` dictionary in `config.py` to add more models.

## Configuration

Edit `config.py` to customize:

- **Chunk Size**: Size of text chunks for processing (default: 1000)
- **Chunk Overlap**: Overlap between chunks (default: 200)
- **Generation Parameters**: Temperature, top_p, max tokens
- **Embedding Model**: Sentence transformer model for embeddings
- **Vector DB Path**: Location for storing vector database

## How It Works

1. **Document Loading**: The system automatically detects the input type and uses the appropriate loader
2. **Processing**: Documents are chunked into smaller pieces for efficient processing
3. **Embedding**: Each chunk is converted to a vector embedding using sentence transformers
4. **Storage**: Embeddings are stored in ChromaDB for fast similarity search
5. **Retrieval**: When answering questions, relevant chunks are retrieved based on similarity
6. **Generation**: The LLM generates answers/summaries using the retrieved context

## Troubleshooting

### YouTube Videos
- Some videos may not have transcripts available
- The video must have captions enabled

### Large Models
- Some models may require significant RAM/VRAM
- Start with smaller models (small, flan-t5-small) if you have limited resources

### PDF Processing
- Ensure PDF files are text-based (not scanned images)
- Use absolute paths for PDF files

## Future Enhancements

- Support for more file formats (Word, Markdown, etc.)
- Batch document processing
- Export summaries and Q&A to files
- Advanced chunking strategies
- Multi-language support
- User authentication and document management

## License

This project is open source and available for personal and commercial use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

