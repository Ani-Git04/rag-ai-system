#!/usr/bin/env python3
"""
Simple script to run the RAG application
"""
import uvicorn
from config import API_HOST, API_PORT

if __name__ == "__main__":
    print(f"Starting RAG AI System on http://{API_HOST}:{API_PORT}")
    print("Press Ctrl+C to stop the server")
    uvicorn.run("app:app", host=API_HOST, port=API_PORT, reload=True)

