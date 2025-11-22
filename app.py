"""
FastAPI application for RAG system
"""
from fastapi import FastAPI, HTTPException, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, List
import uvicorn
from src.document_manager import DocumentManager
from config import AVAILABLE_MODELS, API_HOST, API_PORT

app = FastAPI(title="RAG AI System", version="1.0.0")

# Initialize document manager
doc_manager = DocumentManager()


# Request/Response models
class DocumentRequest(BaseModel):
    source: str
    source_type: Optional[str] = None  # text, pdf, web, youtube


class QuestionRequest(BaseModel):
    question: str
    n_context: Optional[int] = 5


class ModelChangeRequest(BaseModel):
    model_key: str


class SummaryRequest(BaseModel):
    source: Optional[str] = None  # If None, summarize all documents


# API Endpoints
@app.get("/", response_class=HTMLResponse)
async def root():
    """Serve the main UI"""
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RAG AI System</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
                background: white;
                border-radius: 20px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                padding: 40px;
            }
            h1 {
                color: #333;
                margin-bottom: 30px;
                text-align: center;
            }
            .section {
                margin-bottom: 30px;
                padding: 20px;
                background: #f8f9fa;
                border-radius: 10px;
            }
            .section h2 {
                color: #667eea;
                margin-bottom: 15px;
            }
            input, textarea, select, button {
                width: 100%;
                padding: 12px;
                margin: 8px 0;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                font-size: 14px;
            }
            input:focus, textarea:focus, select:focus {
                outline: none;
                border-color: #667eea;
            }
            button {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border: none;
                cursor: pointer;
                font-weight: bold;
                transition: transform 0.2s;
            }
            button:hover {
                transform: translateY(-2px);
            }
            .result {
                margin-top: 15px;
                padding: 15px;
                background: white;
                border-radius: 8px;
                border-left: 4px solid #667eea;
                white-space: pre-wrap;
            }
            .loading {
                color: #667eea;
                font-style: italic;
            }
            .error {
                color: #e74c3c;
                border-left-color: #e74c3c;
            }
            .success {
                color: #27ae60;
                border-left-color: #27ae60;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🤖 RAG AI System</h1>
            
            <div class="section">
                <h2>📝 Add Document</h2>
                <input type="text" id="documentSource" placeholder="Enter text, PDF path, web URL, or YouTube link/ID">
                <button onclick="addDocument()">Add Document</button>
                <div id="addResult"></div>
            </div>
            
            <div class="section">
                <h2>🤖 Change Model</h2>
                <select id="modelSelect">
                    <option value="small">DialoGPT Small</option>
                    <option value="medium" selected>DialoGPT Medium</option>
                    <option value="large">DialoGPT Large</option>
                    <option value="flan-t5-small">Flan-T5 Small</option>
                    <option value="flan-t5-base">Flan-T5 Base</option>
                    <option value="flan-t5-large">Flan-T5 Large</option>
                </select>
                <button onclick="changeModel()">Change Model</button>
                <div id="modelResult"></div>
            </div>
            
            <div class="section">
                <h2>📋 Generate Summary</h2>
                <button onclick="generateSummary()">Generate Summary (All Documents)</button>
                <div id="summaryResult"></div>
            </div>
            
            <div class="section">
                <h2>❓ Ask Question</h2>
                <input type="text" id="questionInput" placeholder="Enter your question">
                <button onclick="askQuestion()">Ask Question</button>
                <div id="questionResult"></div>
            </div>
            
            <div class="section">
                <h2>❓ Generate Questions</h2>
                <input type="number" id="numQuestions" value="5" min="1" max="10">
                <button onclick="generateQuestions()">Generate Questions</button>
                <div id="questionsResult"></div>
            </div>
        </div>
        
        <script>
            async function addDocument() {
                const source = document.getElementById('documentSource').value;
                const resultDiv = document.getElementById('addResult');
                resultDiv.innerHTML = '<div class="loading">Processing...</div>';
                
                try {
                    const response = await fetch('/api/add-document', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({source: source})
                    });
                    const data = await response.json();
                    resultDiv.innerHTML = `<div class="result success">${JSON.stringify(data, null, 2)}</div>`;
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result error">Error: ${error.message}</div>`;
                }
            }
            
            async function changeModel() {
                const modelKey = document.getElementById('modelSelect').value;
                const resultDiv = document.getElementById('modelResult');
                resultDiv.innerHTML = '<div class="loading">Changing model...</div>';
                
                try {
                    const response = await fetch('/api/change-model', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({model_key: modelKey})
                    });
                    const data = await response.json();
                    resultDiv.innerHTML = `<div class="result success">${data.message}</div>`;
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result error">Error: ${error.message}</div>`;
                }
            }
            
            async function generateSummary() {
                const resultDiv = document.getElementById('summaryResult');
                resultDiv.innerHTML = '<div class="loading">Generating summary...</div>';
                
                try {
                    const response = await fetch('/api/summary', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({})
                    });
                    const data = await response.json();
                    resultDiv.innerHTML = `<div class="result">${data.summary}</div>`;
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result error">Error: ${error.message}</div>`;
                }
            }
            
            async function askQuestion() {
                const question = document.getElementById('questionInput').value;
                const resultDiv = document.getElementById('questionResult');
                resultDiv.innerHTML = '<div class="loading">Generating answer...</div>';
                
                try {
                    const response = await fetch('/api/answer', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({question: question})
                    });
                    const data = await response.json();
                    resultDiv.innerHTML = `<div class="result">${data.answer}</div>`;
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result error">Error: ${error.message}</div>`;
                }
            }
            
            async function generateQuestions() {
                const numQuestions = document.getElementById('numQuestions').value;
                const resultDiv = document.getElementById('questionsResult');
                resultDiv.innerHTML = '<div class="loading">Generating questions...</div>';
                
                try {
                    const response = await fetch('/api/generate-questions', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({num_questions: parseInt(numQuestions)})
                    });
                    const data = await response.json();
                    const questionsList = data.questions.map(q => `• ${q}`).join('\n');
                    resultDiv.innerHTML = `<div class="result">${questionsList.replace(/\n/g, '<br>')}</div>`;
                } catch (error) {
                    resultDiv.innerHTML = `<div class="result error">Error: ${error.message}</div>`;
                }
            }
        </script>
    </body>
    </html>
    """
    return html_content


@app.post("/api/add-document")
async def add_document(request: DocumentRequest):
    """Add a document to the system"""
    try:
        result = doc_manager.add_document(request.source)
        return JSONResponse(content=result)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/change-model")
async def change_model(request: ModelChangeRequest):
    """Change the LLM model"""
    try:
        doc_manager.change_model(request.model_key)
        return JSONResponse(content={"message": f"Model changed to {request.model_key}"})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/summary")
async def generate_summary(request: SummaryRequest):
    """Generate summary of documents"""
    try:
        summary = doc_manager.generate_summary(request.source)
        return JSONResponse(content={"summary": summary})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/answer")
async def answer_question(request: QuestionRequest):
    """Answer a question using RAG"""
    try:
        answer = doc_manager.answer_question(request.question, request.n_context or 5)
        return JSONResponse(content={"answer": answer})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/api/generate-questions")
async def generate_questions(request: dict):
    """Generate questions about the documents"""
    try:
        num_questions = request.get("num_questions", 5)
        questions = doc_manager.generate_questions(num_questions)
        return JSONResponse(content={"questions": questions})
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/api/available-models")
async def get_available_models():
    """Get list of available models"""
    return JSONResponse(content={"models": AVAILABLE_MODELS})


if __name__ == "__main__":
    uvicorn.run(app, host=API_HOST, port=API_PORT)

