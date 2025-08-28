from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
import os
import uuid
from typing import List, Dict, Any
from nlp_processor import NLPProcessor
from debate_engine import DebateEngine
from ontology_manager import OntologyManager
from impartiality_analyzer import ImpartialityAnalyzer  # Novo import

app = FastAPI(title="Sistema de Filosofia Computacional Avançado")

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicialização dos componentes
nlp_processor = NLPProcessor()
debate_engine = DebateEngine()
ontology_manager = OntologyManager()
impartiality_analyzer = ImpartialityAnalyzer()  # Novo componente

# ... (código anterior mantido)

@app.post("/analyze-impartiality")
async def analyze_impartiality(file: UploadFile = File(...)):
    """Analisa a imparcialidade de um texto"""
    try:
        # Ler conteúdo do arquivo
        content = await file.read()
        text_content = content.decode("utf-8") if isinstance(content, bytes) else str(content)
        
        # Analisar imparcialidade
        analysis = impartiality_analyzer.analyze_text(text_content)
        
        return JSONResponse(analysis)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na análise de imparcialidade: {str(e)}")

@app.post("/analyze-text")
async def analyze_text(file: UploadFile = File(...)):
    """Analisa texto com processamento NLP avançado"""
    try:
        content = await file.read()
        text_content = content.decode("utf-8") if isinstance(content, bytes) else str(content)
        
        # Processar com NLP
        processed_data = nlp_processor.process_text(text_content)
        
        # Analisar imparcialidade também
        impartiality_analysis = impartiality_analyzer.analyze_text(text_content)
        
        return JSONResponse({
            "nlp_analysis": processed_data,
            "impartiality_analysis": impartiality_analysis
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no processamento: {str(e)}")