import re
from collections import Counter
import matplotlib.pyplot as plt
import io
import base64
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

class ImpartialityAnalyzer:
    def __init__(self):
        self.political_indicators = {
            "esquerda": ["socialismo", "comunismo", "revolução", "proletariado", "igualdade", "coletivo"],
            "direita": ["capitalismo", "liberalismo", "mercado", "propriedade", "indivíduo", "tradição"],
            "centro": ["democracia", "diálogo", "consenso", "moderação", "equilíbrio", "reforma"]
        }
        
        self.philosophical_indicators = {
            "materialismo": ["matéria", "experiência", "ciência", "realidade", "dialética"],
            "idealismo": ["ideia", "espírito", "razão", "absoluto", "consciência"],
            "existencialismo": ["existência", "liberdade", "angústia", "autenticidade", "nada"],
            "estoicismo": ["virtude", "razão", "autocontrole", "natureza", "destino"]
        }
    
    def analyze_text(self, text: str) -> dict:
        """Analisa a imparcialidade de um texto"""
        # Análise de sentimento
        sentiment = self.analyze_sentiment(text)
        
        # Análise política
        political_bias = self.analyze_political_bias(text)
        
        # Análise filosófica
        philosophical_leaning = self.analyze_philosophical_leaning(text)
        
        # Cálculo de imparcialidade
        impartiality_score = self.calculate_impartiality(political_bias, philosophical_leaning)
        
        # Gerar visualizações
        charts = self.generate_charts(political_bias, philosophical_leaning, impartiality_score)
        
        return {
            "impartiality_score": impartiality_score,
            "sentiment_analysis": sentiment,
            "political_bias": political_bias,
            "philosophical_leaning": philosophical_leaning,
            "charts": charts,
            "recommendations": self.generate_recommendations(impartiality_score, political_bias)
        }
    
    def analyze_sentiment(self, text: str) -> dict:
        """Analisa o sentimento do texto"""
        sia = SentimentIntensityAnalyzer()
        scores = sia.polarity_scores(text)
        
        return {
            "positive": scores["pos"],
            "negative": scores["neg"],
            "neutral": scores["neu"],
            "compound": scores["compound"]
        }
    
    def analyze_political_bias(self, text: str) -> dict:
        """Analisa o viés político do texto"""
        text_lower = text.lower()
        results = {}
        
        for倾向, terms in self.political_indicators.items():
            count = sum(1 for term in terms if term in text_lower)
            results[倾向] = count
        
        total = sum(results.values())
        if total > 0:
            for key in results:
                results[key] = (results[key] / total) * 100
        
        return results
    
    def analyze_philosophical_leaning(self, text: str) -> dict:
        """Analisa a inclinação filosófica do texto"""
        text_lower = text.lower()
        results = {}
        
        for school, terms in self.philosophical_indicators.items():
            count = sum(1 for term in terms if term in text_lower)
            results[school] = count
        
        total = sum(results.values())
        if total > 0:
            for key in results:
                results[key] = (results[key] / total) * 100
        
        return results
    
    def calculate_impartiality(self, political_bias: dict, philosophical_leaning: dict) -> float:
        """Calcula o score de imparcialidade"""
        # Quanto mais distribuído, mais imparcial
        political_values = list(political_bias.values())
        philosophical_values = list(philosophical_leaning.values())
        
        # Calcular entropia (medida de distribuição)
        political_entropy = self.calculate_entropy(political_values)
        philosophical_entropy = self.calculate_entropy(philosophical_values)
        
        # Score final (0-100)
        impartiality = (political_entropy + philosophical_entropy) * 50
        return min(100, max(0, impartiality))
    
    def calculate_entropy(self, values):
        """Calcula a entropia de uma distribuição"""
        from math import log
        total = sum(values)
        if total == 0:
            return 0
        
        entropy = 0
        for value in values:
            if value > 0:
                p = value / total
                entropy -= p * log(p)
        
        return entropy / log(len(values)) if len(values) > 1 else 0
    
    def generate_charts(self, political_bias: dict, philosophical_leaning: dict, impartiality: float):
        """Gera gráficos para visualização"""
        charts = {}
        
        # Gráfico de viés político
        charts["political_chart"] = self.create_pie_chart(
            political_bias,
            "Distribuição de Viés Político",
            ["Esquerda", "Direita", "Centro"]
        )
        
        # Gráfico de inclinação filosófica
        charts["philosophical_chart"] = self.create_pie_chart(
            philosophical_leaning,
            "Inclinação Filosófica",
            list(philosophical_leaning.keys())
        )
        
        # Gráfico de imparcialidade
        charts["impartiality_chart"] = self.create_gauge_chart(impartiality)
        
        return charts
    
    def create_pie_chart(self, data: dict, title: str, labels: list):
        """Cria um gráfico de pizza"""
        plt.figure(figsize=(8, 6))
        values = list(data.values())
        colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#f9ca24', '#6c5ce7']
        
        plt.pie(values, labels=labels, colors=colors[:len(values)], autopct='%1.1f%%')
        plt.title(title)
        
        # Salvar como base64
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png')
        img_buffer.seek(0)
        img_str = base64.b64encode(img_buffer.read()).decode('utf-8')
        plt.close()
        
        return f"data:image/png;base64,{img_str}"
    
    def create_gauge_chart(self, score: float):
        """Cria um gráfico de gauge para imparcialidade"""
        plt.figure(figsize=(10, 8))
        
        # Configurar o gauge
        colors = ['#ff4757', '#ffa502', '#2ed573']
        ranges = [0, 40, 70, 100]
        
        # Desenhar o gauge
        for i in range(len(ranges)-1):
            plt.barh(0, ranges[i+1]-ranges[i], left=ranges[i], color=colors[i], height=0.5)
        
        # Adicionar ponteiro
        plt.barh(0, 2, left=score-1, color='black', height=0.1)
        plt.text(score, 0.6, f'{score:.1f}%', ha='center', va='bottom', fontsize=14, fontweight='bold')
        
        plt.xlim(0, 100)
        plt.ylim(-1, 1)
        plt.title('Score de Imparcialidade')
        plt.axis('off')
        
        # Salvar como base64
        img_buffer = io.BytesIO()
        plt.savefig(img_buffer, format='png', bbox_inches='tight')
        img_buffer.seek(0)
        img_str = base64.b64encode(img_buffer.read()).decode('utf-8')
        plt.close()
        
        return f"data:image/png;base64,{img_str}"
    
    def generate_recommendations(self, impartiality: float, political_bias: dict) -> list:
        """Gera recomendações para melhorar a imparcialidade"""
        recommendations = []
        
        if impartiality < 50:
            recommendations.append("Considere apresentar perspectivas opostas para balancear o conteúdo.")
        
        if max(political_bias.values()) > 70:
            dominant_bias = max(political_bias, key=political_bias.get)
            recommendations.append(f"O texto apresenta forte viés {dominant_bias}. Inclua mais perspectivas de outras orientações políticas.")
        
        if impartiality > 80:
            recommendations.append("Excelente equilíbrio de perspectivas! O texto mantém boa imparcialidade.")
        
        return recommendations