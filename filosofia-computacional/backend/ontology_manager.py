class OntologyManager:
    def __init__(self):
        self.concepts = {}
        self.relations = []
    
    def add_concepts(self, concepts: list, source: str):
        """Adiciona conceitos à ontologia"""
        for concept_data in concepts:
            concept = concept_data["concept"]
            
            if concept not in self.concepts:
                self.concepts[concept] = {
                    "occurrences": 0,
                    "sources": set(),
                    "sentences": []
                }
            
            self.concepts[concept]["occurrences"] += 1
            self.concepts[concept]["sources"].add(source)
            self.concepts[concept]["sentences"].append(concept_data["sentence"])
    
    def get_ontology_graph(self) -> dict:
        """Retorna a ontologia em formato de grafo"""
        nodes = [{"id": concept, "label": concept, "size": data["occurrences"]} 
                for concept, data in self.concepts.items()]
        
        # Gerar relações básicas baseadas na co-ocorrência
        relations = []
        concepts_list = list(self.concepts.keys())
        
        for i, concept1 in enumerate(concepts_list):
            for concept2 in concepts_list[i+1:]:
                # Simular relação (em implementação real, usaria análise semântica)
                if random.random() > 0.7:  # 30% de chance de relação
                    relation_type = random.choice(["related", "opposes", "complements"])
                    relations.append({
                        "source": concept1,
                        "target": concept2,
                        "type": relation_type
                    })
        
        return {
            "nodes": nodes,
            "links": relations
        }