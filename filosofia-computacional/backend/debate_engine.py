import random
import json
from datetime import datetime

class DebateEngine:
    def __init__(self):
        # Bibliotecas de conhecimento filosófico, político e histórico
        self.knowledge_base = self.load_knowledge_base()
        
        # Escolas filosóficas com posicionamentos específicos
        self.schools = {
            "estoicismo": {
                "style": "lógico",
                "key_concepts": ["virtude", "razão", "autocontrole", "natureza", "destino"],
                "tone": "sereno",
                "representatives": ["Sêneca", "Marco Aurélio", "Epicteto"],
                "political_leaning": "centro",
                "epistemology": "racionalista"
            },
            "existencialismo": {
                "style": "dialético",
                "key_concepts": ["liberdade", "existência", "angústia", "autenticidade", "nada"],
                "tone": "passional",
                "representatives": ["Sartre", "Camus", "Kierkegaard", "Nietzsche"],
                "political_leaning": "esquerda",
                "epistemology": "fenomenológica"
            },
            "idealismo": {
                "style": "racional",
                "key_concepts": ["ideia", "espírito", "razão", "absoluto", "dialética"],
                "tone": "sistemático",
                "representatives": ["Hegel", "Platão", "Kant", "Fichte"],
                "political_leaning": "centro-direita",
                "epistemology": "idealista"
            },
            "materialismo": {
                "style": "empírico",
                "key_concepts": ["matéria", "experiência", "ciência", "realidade", "dialética"],
                "tone": "crítico",
                "representatives": ["Marx", "Engels", "Demócrito", "Epicuro"],
                "political_leaning": "esquerda",
                "epistemology": "materialista"
            },
            "liberalismo": {
                "style": "pragmático",
                "key_concepts": ["liberdade", "indivíduo", "mercado", "direitos", "propriedade"],
                "tone": "racional",
                "representatives": ["Locke", "Smith", "Hayek", "Friedman"],
                "political_leaning": "direita",
                "epistemology": "empirista"
            }
        }
    
    def load_knowledge_base(self):
        """Carrega a base de conhecimento de filosofia, política e história"""
        return {
            "historical_events": {
                "revolução_francesa": "1789-1799: Queda da monarquia, ascensão dos ideais iluministas",
                "revolução_industrial": "Século XVIII-XIX: Transformação tecnológica e social",
                "guerras_mundiais": "1914-1918 e 1939-1945: Conflitos globais que moldaram o século XX"
            },
            "political_concepts": {
                "democracia": "Governo do povo, para o povo",
                "socialismo": "Propriedade coletiva dos meios de produção",
                "capitalismo": "Economia baseada na propriedade privada e mercado",
                "liberalismo": "Primazia da liberdade individual"
            },
            "philosophical_concepts": {
                "epistemologia": "Teoria do conhecimento",
                "ontologia": "Estudo do ser",
                "ética": "Estudo dos valores morais",
                "estética": "Estudo da beleza e arte"
            }
        }
    
    def simulate_debate(self, schools: list, topic: str, rounds: int = 3) -> dict:
        """Simula um debate entre escolas filosóficas com conhecimento real"""
        if not all(school in self.schools for school in schools):
            raise ValueError("Escola filosófica não suportada")
        
        debate = {
            "topic": topic,
            "participants": schools,
            "timestamp": datetime.now().isoformat(),
            "rounds": []
        }
        
        # Gerar rodadas de debate
        for round_num in range(rounds):
            round_data = {
                "round": round_num + 1,
                "arguments": []
            }
            
            for school in schools:
                argument = self.generate_knowledgeable_argument(school, topic, round_num, debate["rounds"])
                round_data["arguments"].append({
                    "school": school,
                    "argument": argument,
                    "leaning": self.schools[school]["political_leaning"]
                })
            
            debate["rounds"].append(round_data)
        
        # Adicionar análise e síntese
        debate["analysis"] = self.analyze_debate(debate)
        debate["synthesis"] = self.generate_synthesis(debate)
        
        return debate
    
    def generate_knowledgeable_argument(self, school: str, topic: str, round_num: int, previous_rounds: list) -> str:
        """Gera argumentos com base no conhecimento real"""
        profile = self.schools[school]
        
        # Padrões de argumentação baseados no conhecimento
        templates = [
            self.generate_historical_argument(profile, topic),
            self.generate_philosophical_argument(profile, topic),
            self.generate_political_argument(profile, topic),
            self.generate_counter_argument(profile, topic, previous_rounds)
        ]
        
        # Selecionar e refinar o argumento
        argument = random.choice(templates)
        argument = self.add_rhetorical_elements(argument, profile["style"])
        
        return argument
    
    def generate_historical_argument(self, profile: dict, topic: str) -> str:
        """Gera argumentos com base em eventos históricos"""
        historical_examples = list(self.knowledge_base["historical_events"].keys())
        example = random.choice(historical_examples)
        
        templates = [
            f"Historicamente, o {example} demonstra que {topic} é fundamental porque {self.knowledge_base['historical_events'][example]}.",
            f"Como visto no {example}, {topic} sempre foi crucial para o desenvolvimento humano.",
            f"A lição do {example} nos ensina que {topic} deve ser entendido através de {random.choice(profile['key_concepts'])}."
        ]
        
        return random.choice(templates)
    
    def generate_philosophical_argument(self, profile: dict, topic: str) -> str:
        """Gera argumentos com base em conceitos filosóficos"""
        philosophical_terms = list(self.knowledge_base["philosophical_concepts"].keys())
        term = random.choice(philosophical_terms)
        representative = random.choice(profile["representatives"])
        
        templates = [
            f"Do ponto de vista {term}, {topic} relaciona-se com {self.knowledge_base['philosophical_concepts'][term]}.",
            f"{representative} argumentaria que {topic} é uma manifestação de {random.choice(profile['key_concepts'])}.",
            f"A perspectiva {profile['epistemology']} demonstra que {topic} deve ser compreendido através da {term}."
        ]
        
        return random.choice(templates)
    
    def generate_political_argument(self, profile: dict, topic: str) -> str:
        """Gera argumentos com base em conceitos políticos"""
        political_terms = list(self.knowledge_base["political_concepts"].keys())
        term = random.choice(political_terms)
        
        templates = [
            f"Politicamente, {topic} está intrinsecamente ligado ao {term} porque {self.knowledge_base['political_concepts'][term]}.",
            f"Como escola de {profile['political_leaning']}, defendemos que {topic} deve ser abordado através do {term}.",
            f"A relação entre {topic} e {term} é evidente quando consideramos {random.choice(profile['key_concepts'])}."
        ]
        
        return random.choice(templates)
    
    def generate_counter_argument(self, profile: dict, topic: str, previous_rounds: list) -> str:
        """Gera contra-argumentos baseados nos rounds anteriores"""
        if not previous_rounds:
            return self.generate_philosophical_argument(profile, topic)
        
        # Encontrar argumentos opostos para refutar
        opposing_arguments = []
        for round_data in previous_rounds:
            for arg in round_data["arguments"]:
                if arg["school"] != profile:
                    opposing_arguments.append(arg["argument"])
        
        if not opposing_arguments:
            return self.generate_philosophical_argument(profile, topic)
        
        opposing_arg = random.choice(opposing_arguments)
        
        templates = [
            f"Contrariando o argumento anterior, {topic} deve ser entendido como {random.choice(profile['key_concepts'])}.",
            f"Embora se afirme que {opposing_arg[:100]}..., nossa perspectiva {profile['epistemology']} demonstra o contrário.",
            f"A visão oposta sobre {topic} falha em considerar {random.choice(profile['key_concepts'])}."
        ]
        
        return random.choice(templates)
    
    def add_rhetorical_elements(self, argument: str, style: str) -> str:
        """Adiciona elementos retóricos baseados no estilo da escola"""
        if style == "lógico":
            enhancements = ["Logicamente, ", "Segundo a razão, ", "Dedutivamente, "]
        elif style == "dialético":
            enhancements = ["Dialeticamente, ", "Na contradição, ", "Na síntese, "]
        elif style == "empírico":
            enhancements = ["Empiricamente, ", "Baseado na experiência, ", "Observacionalmente, "]
        else:
            enhancements = ["Certamente, ", "Evidentemente, ", "Inquestionavelmente, "]
        
        return random.choice(enhancements) + argument
    
    def analyze_debate(self, debate: dict) -> dict:
        """Analisa o debate e retorna métricas"""
        arguments_count = sum(len(round_data["arguments"]) for round_data in debate["rounds"])
        schools = debate["participants"]
        
        return {
            "total_arguments": arguments_count,
            "schools_participating": schools,
            "political_spectrum": [self.schools[school]["political_leaning"] for school in schools],
            "analysis_timestamp": datetime.now().isoformat()
        }
    
    def generate_synthesis(self, debate: dict) -> str:
        """Gera uma síntese do debate"""
        schools = debate["participants"]
        spectrum = [self.schools[school]["political_leaning"] for school in schools]
        
        synthesis = f"Este debate entre {', '.join(schools)} sobre '{debate['topic']}' "
        synthesis += f"demonstrou a complexidade multidimensional da questão. "
        synthesis += f"O espectro político variou de {min(spectrum)} a {max(spectrum)}, "
        synthesis += "mostrando diferentes abordagens filosóficas para o mesmo problema. "
        synthesis += "Cada escola contribuiu com insights valiosos, revelando facetas distintas da realidade."
        
        return synthesis