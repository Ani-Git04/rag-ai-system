"""
Configuration settings for the RAG application
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Hugging Face Configuration
HF_TOKEN = os.getenv("HF_TOKEN", "")
HF_MODEL_NAME = os.getenv("HF_MODEL_NAME", "microsoft/DialoGPT-medium")

# Available free Hugging Face models for text generation
AVAILABLE_MODELS = {
    "small": "microsoft/DialoGPT-small",
    "medium": "microsoft/DialoGPT-medium",
    "large": "microsoft/DialoGPT-large",
    "flan-t5-small": "google/flan-t5-small",
    "flan-t5-base": "google/flan-t5-base",
    "flan-t5-large": "google/flan-t5-large",
    "mistral-7b": "mistralai/Mistral-7B-Instruct-v0.1",
    "zephyr-7b": "HuggingFaceH4/zephyr-7b-beta",
}

# Embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Vector Database
VECTOR_DB_PATH = os.getenv("VECTOR_DB_PATH", "./vector_db")

# API Configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", "8000"))

# Chunking configuration
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Generation parameters
MAX_NEW_TOKENS = 512
TEMPERATURE = 0.7
TOP_P = 0.9

