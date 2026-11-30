# --- PADRÃO ESCOLHIDO: STRATEGY ---

from abc import ABC, abstractmethod

class AnalysisStrategy(ABC):
    @abstractmethod

    def analyze(self, participants: list) -> dict:
        pass

# --- INDICE DE SUPORTE PERCEBIDO ---

# vai analisar o nível de suporte baseado em benefícios, possibilidade de afastamento, conhecimento sobre opções de cuidado, busca por ajuda, percepção sobre anonimato, existencia de programas de bem estar, consequências negativas na carreira    

class PerceivedSupportAnalysis(AnalysisStrategy):   

    def analyze(self, participants: list) -> dict:
        results = {
            'Baixo Suporte': 0, 
            'Suporte Intermediário': 0, 
            'Alto Suporte': 0
        }

        for participant in participants:
            score = 0

            if getattr(participant, 'benefits', '') == 'Yes': # peso 4
                score += 4

            if getattr(participant, 'leave', '') in ['Somewhat easy', 'Very easy']: # peso 4
                score += 4

            if getattr(participant, 'care_options', '') == 'Yes': # peso 3
                score += 3

            if getattr(participant, 'wellness_program', '') == 'Yes': # peso 2
                score += 2

            if getattr(participant, 'seek_help', '') == 'Yes': # peso 2
                score += 2
 
            if getattr(participant, 'anonymity', '') == 'Yes': # peso 1
                score += 1

            if getattr(participant, 'mental_health_consequence', '') == 'No': # peso 1
                score += 1

            if score <= 6:
                results['Baixo Suporte'] += 1

            elif score <= 12:
                results['Suporte Intermediário'] += 1

            else:
                results['Alto Suporte'] += 1

        return results

# --- INDICE DE ABERTURA DENTRO DO TRABALHO ---

# vai analisar abertura e segurança dentro do ambiente de trabalho de acordo com consequências negativas na carreira, abertura para conversar com colegas e supervisores, abordagem de questões de saúde mental em entrevistas de emprego e percepção da importancia da saúde física em relação à mental

class PerceivedOpennessAnalysis(AnalysisStrategy):  

    def analyze(self, participants: list) -> dict:
            results = {
                'Baixa Abertura': 0, 
                'Abertura Intermediária': 0, 
                'Alta Abertura': 0
            }
    
            for participant in participants:
                score = 0
    
                if getattr(participant, 'mental_health_consequence', '') == 'No': # peso 4
                    score += 4
    
                if getattr(participant, 'coworkers', '') in ['Yes', 'Some of them']: # peso 3
                    score += 3
    
                if getattr(participant, 'supervisor', '') in ['Yes', 'Some of them']: # peso 3
                    score += 3
                
                if getattr(participant, 'mental_health_interview', '') == 'Yes': # peso 2
                    score += 2
    
                if getattr(participant, 'mental_vs_physical', '') == 'Yes': # peso 2
                    score += 1
    
                if score <= 4:
                    results['Baixa Abertura'] += 1
    
                elif score <= 9:
                    results['Abertura Intermediária'] += 1
    
                else:
                    results['Alta Abertura'] += 1
    
            return results