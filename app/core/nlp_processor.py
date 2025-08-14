import spacy
import re
from typing import Dict, List

class NLPProcessor:
    def __init__(self, model_name: str = "ru_core_news_sm"):
        self.nlp = spacy.load(model_name)
        
    def extract_entities(self, text: str) -> Dict:
        """Извлечение сущностей"""
        doc = self.nlp(text)
        entities = {
            'countries': [],
            'financial_instruments': [],
            'events': [],
            'dates': []
        }
        
        for ent in doc.ents:
            if ent.label_ == "GPE":  # Географические объекты
                entities['countries'].append(ent.text)
            elif ent.label_ == "ORG":  # Организации
                entities['financial_instruments'].append(ent.text)
                
        return entities
    
    def classify_news_importance(self, text: str) -> float:
        """Классификация важности новости"""
        keywords = {
            'high': ['высокий', 'низкий', 'важно', 'решающее', 'контроль'],
            'medium': ['средний', 'обычный', 'ожидается', 'предполагается'],
            'low': ['низкий', 'простой', 'информация']
        }
        
        score = 0
        text_lower = text.lower()
        
        for importance, words in keywords.items():
            for word in words:
                if word in text_lower:
                    if importance == 'high':
                        score += 2
                    elif importance == 'medium':
                        score += 1
        return min(score / 2, 1.0)