from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
import uuid
from typing import List, Dict, Any
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import RSLPStemmer
from nltk.sentiment import SentimentIntensityAnalyzer
import re
from collections import Counter
import random
from datetime import datetime

# Configuração do app
app = FastAPI(title="Sistema de Filosofia Computacional")

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Download dos recursos do NLTK
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
    
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
    
try:
    nltk.data.find('vader_lexicon')
except LookupError:
    nltk.download('vader_lexicon')

# Inicializar analisador de sentimentos
sia = SentimentIntensityAnalyzer()

# Diretório para uploads
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

class NLPProcessor:
    def __init__(self):
        self.stop_words = set(stopwords.words('portuguese'))
        self.stemmer = RSLPStemmer()
        self.philosophical_terms = [
            "filosofia", "filosófico", "filosófica", "ética", "moral", "existência",
            "essência", "razão", "lógica", "metafísica", "epistemologia", "ontologia",
            "dialética", "fenomenologia", "existencialismo", "estoicismo", "racionalismo",
            "empirismo", "idealismo", "materialismo", "liberdade", "consciência", "realidade"
        ]

    def process_text(self, text: str) -> dict:
        doc = word_tokenize(text.lower(), language='portuguese')
        filtered_tokens = [token for token in doc if token.isalpha() and token not in self.stop_words]
        stemmed_tokens = [self.stemmer.stem(token) for token in filtered_tokens]
        citations = self.extract_citations(text)
        term_freq = Counter(filtered_tokens)
        
        return {
            "tokens": filtered_tokens[:100],
            "stemmed_tokens": stemmed_tokens[:100],
            "citations": citations,
            "term_frequency": dict(term_freq.most_common(20))
        }

    def extract_citations(self, text: str) -> list:
        pattern = r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s*\((\d{4})\)'
        citations = re.findall(pattern, text)
        return [{"author": auth, "year": year} for auth, year in citations]

    def extract_concepts(self, text: str) -> list:
        sentences = re.split(r'[.!?]', text)
        concepts = []
        
        for sentence in sentences:
            for term in self.philosophical_terms:
                if term in sentence.lower():
                    concepts.append({
                        "concept": term,
                        "sentence": sentence.strip(),
                        "context": sentence[:100] + "..." if len(sentence) > 100 else sentence
                    })
        return concepts

# Inicializar processador
nlp_processor = NLPProcessor()

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    try:
        file_id = str(uuid.uuid4())
        file_path = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
        
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        text_content = content.decode("utf-8") if isinstance(content, bytes) else str(content)
        processed_data = nlp_processor.process_text(text_content)
        concepts = nlp_processor.extract_concepts(text_content)
        
        return JSONResponse({
            "file_id": file_id,
            "filename": file.filename,
            "processed_data": processed_data,
            "concepts": concepts
        })
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no processamento: {str(e)}")

@app.post("/debate")
async def start_debate(schools: List[str], topic: str):
    try:
        # Simular um debate
        debate_result = {
            "topic": topic,
            "participants": schools,
            "rounds": []
        }
        
        for round_num in range(3):
            round_data = {"round": round_num + 1, "arguments": []}
            
            for school in schools:
                argument = f"{school.capitalize()} argumenta que {topic} é fundamental para o desenvolvimento humano."
                round_data["arguments"].append({"school": school, "argument": argument})
            
            debate_result["rounds"].append(round_data)
        
        debate_result["synthesis"] = f"O debate sobre {topic} demonstrou diversas perspectivas filosóficas."
        
        return JSONResponse(debate_result)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro no debate: {str(e)}")

@app.get("/ontology")
async def get_ontology():
    try:
        # Simular uma ontologia
        ontology = {
            "nodes": [
                {"id": "filosofia", "label": "filosofia", "size": 20},
                {"id": "ética", "label": "ética", "size": 15},
                {"id": "existência", "label": "existência", "size": 12}
            ],
            "links": [
                {"source": "filosofia", "target": "ética", "type": "related"},
                {"source": "filosofia", "target": "existência", "type": "related"}
            ]
        }
        return JSONResponse(ontology)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na ontologia: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)