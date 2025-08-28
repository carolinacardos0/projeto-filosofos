import requests
import json
from SPARQLWrapper import SPARQLWrapper, JSON
import aiohttp
import asyncio

class KnowledgeIntegrator:
    def __init__(self):
        self.sparql = SPARQLWrapper("https://query.wikidata.org/sparql")
        self.philpapers_base = "https://philpapers.org"
        self.stanford_base = "https://plato.stanford.edu"
    
    async def query_wikidata(self, query):
        """Consulta a Wikidata para informações filosóficas"""
        self.sparql.setQuery(query)
        self.sparql.setReturnFormat(JSON)
        try:
            results = self.sparql.query().convert()
            return results["results"]["bindings"]
        except Exception as e:
            print(f"Erro na consulta Wikidata: {e}")
            return []
    
    async def search_philpapers(self, concept):
        """Busca conceitos no PhilPapers"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.philpapers_base}/archives/search.pl",
                    params={"query": concept, "format": "json"}
                ) as response:
                    if response.status == 200:
                        return await response.json()
                    return []
        except Exception as e:
            print(f"Erro no PhilPapers: {e}")
            return []
    
    async def get_stanford_entry(self, concept):
        """Obtém entradas da Stanford Encyclopedia"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"{self.stanford_base}/entries/{concept.replace(' ', '-').lower()}/"
                ) as response:
                    if response.status == 200:
                        return await response.text()
                    return None
        except Exception as e:
            print(f"Erro na Stanford Encyclopedia: {e}")
            return None
    
    async def get_philosopher_info(self, philosopher_name):
        """Obtém informações completas sobre um filósofo"""
        # Consulta Wikidata
        query = f"""
        SELECT ?philosopher ?philosopherLabel ?birthDate ?deathDate ?schoolLabel ?mainInterestLabel 
        WHERE {{
          ?philosopher wdt:P31 wd:Q5;
                      wdt:P106 wd:Q4964182;
                      rdfs:label "{philosopher_name}"@pt.
          OPTIONAL {{ ?philosopher wdt:P569 ?birthDate. }}
          OPTIONAL {{ ?philosopher wdt:P570 ?deathDate. }}
          OPTIONAL {{ ?philosopher wdt:P101 ?school. }}
          OPTIONAL {{ ?philosopher wdt:P921 ?mainInterest. }}
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "pt,en". }}
        }}
        """
        return await self.query_wikidata(query)
    
    async def get_concept_relations(self, concept):
        """Obtém relações de conceitos filosóficos"""
        query = f"""
        SELECT ?concept ?conceptLabel ?relatedConcept ?relatedConceptLabel ?relationType
        WHERE {{
          ?concept wdt:P31 wd:Q9418;
                   rdfs:label "{concept}"@pt.
          ?concept ?relationType ?relatedConcept.
          ?relatedConcept wdt:P31 wd:Q9418.
          SERVICE wikibase:label {{ bd:serviceParam wikibase:language "pt,en". }}
        }}
        """
        return await self.query_wikidata(query)