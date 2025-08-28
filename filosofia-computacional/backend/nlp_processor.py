import spacy
import re
from collections import Counter

class NLPProcessor:
    def __init__(self):
        # Carregar modelo em português do spaCy
        try:
            self.nlp = spacy.load("pt_core_news_sm")
        except:
            # Se o modelo não estiver instalado, tentar baixar
            import os
            os.system("python -m spacy download pt_core_news_sm")
            self.nlp = spacy.load("pt_core_news_sm")
        
        # Lista de termos filosóficos comuns (pode ser expandida)
        self.philosophical_terms = [
            "filosofia", "filosófico", "filosófica", "ética", "moral", "existência",
            "essência", "razão", "lógica", "metafísica", "epistemologia", "ontologia",
            "dialética", "fenomenologia", "existencialismo", "estoicismo", "racionalismo",
            "empirismo", "idealismo", "materialismo", "liberdade", "consciência", "realidade"
        ]
    
    def process_text(self, text: str) -> dict:
        """Processa o texto e extrai informações relevantes"""
        doc = self.nlp(text)
        
        # Tokenização e lematização
        tokens = [token.lemma_ for token in doc if not token.is_stop and not token.is_punct and token.is_alpha]
        
        # Reconhecimento de entidades nomeadas
        entities = [(ent.text, ent.label_) for ent in doc.ents]
        
        # Extração de citações
        citations = self.extract_citations(text)
        
        # Frequência de termos
        term_freq = Counter(tokens)
        
        return {
            "tokens": tokens[:100],  # Limitar para demonstração
            "entities": entities,
            "citations": citations,
            "term_frequency": dict(term_freq.most_common(20))
        }
    
    def extract_citations(self, text: str) -> list:
        """Extrai citações de autores (simplificado)"""
        # Padrão simples para nomes em maiúsculas seguidos por ano
        pattern = r'([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\s*\((\d{4})\)'
        citations = re.findall(pattern, text)
        return [{"author": auth, "year": year} for auth, year in citations]
    
    def extract_concepts(self, text: str) -> list:
        """Extrai conceitos filosóficos do texto"""
        doc = self.nlp(text)
        concepts = []
        
        for sent in doc.sents:
            for term in self.philosophical_terms:
                if term in sent.text.lower():
                    concepts.append({
                        "concept": term,
                        "sentence": sent.text,
                        "context": " ".join([str(tok) for tok in sent][max(0, sent.start-2):min(len(doc), sent.end+2)])
                    })
        
        return concepts