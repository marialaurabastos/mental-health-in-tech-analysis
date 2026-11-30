from people import Participant
from strategies import AnalysisStrategy, PerceivedSupportAnalysis, PerceivedOpennessAnalysis

# --- CÁLCULOS PARA ANÁLISES ---

class SurveyAnalysis:

    def __init__(self, participant):
        self.participants = participant
        
        # faz as respostas em texto serem traduzidas para números

        self.response_label = {
            '1': 'Yes',
            '2': 'No',
            '3': "Don't know"
        }

# --- FORMATAÇÃO DOS RESULTADOS EM TABELA (APENAS PARA VISUALIZAÇÃO) ---

    def _format_table(self, count_dict, limit=None, sort_desc=True):
        total = sum(count_dict.values())
        items = list(count_dict.items())
        
        if sort_desc:
            items = sorted(items, key=lambda x: x[1], reverse=True)

        if limit:
            items = items[:limit]

        max_len = max(len(str(k)) for k, _ in items) if items else 10
        col_width = max(max_len, 14)
        sep_line = f"+{'-' * (col_width + 2)}+{'-' * 8}+{'-' * 10}+"

        lines = [
            sep_line,
            f"| {'Categoria':<{col_width}} | {'Qtd':>6} | {'%':>8} |",
            sep_line
        ]

        for key, value in items:
            pct = (value / total * 100) if total > 0 else 0
            lines.append(f"| {str(key):<{col_width}} | {value:>6} | {pct:>7.1f}% |")

        lines.append(sep_line)
        return "\n".join(lines) 

# --- MÉDIA DAS IDADES ---

    def average_age(self):
        age_sum = 0
        for participant in self.participants:
            age_sum += participant.Age
        return age_sum / len(self.participants) if len(self.participants) > 0 else 0

# --- CONTAGEM POR ATRIBUTOS PARA SER USADA POSTERIORMENTE ---

    def count_by_attribute(self, attribute_name, target_value=1):
        real_target = self.response_label.get(str(target_value), target_value)
        count = 0
        for participant in self.participants:
            response_value = getattr(participant, attribute_name)
            
            # usado para lidar com atributos que podem ter múltiplos valores, como 'leave' que pode ser 'Somewhat easy' ou 'Very easy'
            if isinstance(real_target, (list, tuple, set)):
                if response_value in real_target:
                    count += 1
            else:
                if response_value == real_target:
                    count += 1
        return count

# --- AGRUPAMENTO POR ATRIBUTOS PARA SER USADA POSTERIORMENTE ---

    def group_by_attribute(self, attribute_name, limit=None):
        count_dict = {}
        for participant in self.participants:
            response_value = getattr(participant, attribute_name)
            if response_value in count_dict:
                count_dict[response_value] += 1
            else:
                count_dict[response_value] = 1 

        return self._format_table(count_dict, limit=limit) 
    
# --- PORCENTAGEM POR ATRIBUTOS PARA SER USADA POSTERIORMENTE ---

    def percentage_by_attribute(self, attribute_name, target_value=1):
        total = len(self.participants)
        count = self.count_by_attribute(attribute_name, target_value)
        return (count / total) * 100 if total > 0 else 0

# --- COMPARAÇÃO POR GRUPOS ---

    def group_comparison(self, attribute_name, target_value=1):
        real_target = self.response_label.get(str(target_value), target_value)
        filtered_group = []
        for participant in self.participants:
            response_group = getattr(participant, attribute_name)
            if response_group == real_target:
                filtered_group.append(participant)
        return filtered_group

# --- CRUZAMENTO DE RESPOSTAS PARA COMPARAÇÃO ---
# vai cruzar um grupo com um indicador e exibir a porcentagem para cada comparação
    def compare_groups(self, *attributes):
        results = {}

        for participant in self.participants:

            #vai pegar o valor de cada atributo passado no objeto participant
            parts = [
                f"{attr} ({getattr(participant, attr, 'Não informado')})"
                for attr in attributes
            ]

            # vai juntar todos
            label = " + ".join(parts)

            if label in results:
                results[label] += 1
            else:
                results[label] = 1

        return self._format_table(results)

# --- FILTRO DE PARTICIPANTES POR VALOR EXATO ---

    def filter_by_attribute(self, attribute_name, target_value):
        target_str = str(target_value).strip().lower()
        filtered_participants = []

        for participant in self.participants:
            value = str(getattr(participant, attribute_name, '')).strip().lower()
            
            if value == target_str:
                filtered_participants.append(participant)

        return filtered_participants

# --- PESQUISA POR SUBSTRING NOS COMENTÁRIOS ---
# vai varrer a lista de participantes e verificar respostas correspondentes com o texto digitado
    def search_comments(self, term):
        term_clean = term.strip().lower()
        matching_ans = []

        if not term_clean:
            return matching_ans

        for participant in self.participants:
            comment = str(getattr(participant, 'comments', '')).strip()
            comment_lower = comment.lower() 

            if comment and comment_lower != 'no comment' and term_clean in comment_lower:
                matching_ans.append(comment)

        return matching_ans

# --- ORDENAÇÃO ---
# ordena os participantes por múltiplos atributos e exibe os dados consolidados dos grupos
    def multilevel_sort(self, primary_attr, secondary_attr):
        sorted_list = sorted(
            self.participants,
            key=lambda p: (
                str(getattr(p, primary_attr, '')),
                int(getattr(p, secondary_attr, 0)) if secondary_attr == 'Age' else str(getattr(p, secondary_attr, ''))
            )
        )

        results = {}
        for participant in sorted_list:
            val1 = getattr(participant, primary_attr, 'Não informado')
            val2 = getattr(participant, secondary_attr, 'Não informado')
            label = f"{primary_attr}: {val1} | {secondary_attr}: {val2}"

            if label in results:
                results[label] += 1
            else:
                results[label] = 1

        return self._format_table(results, sort_desc=False)


# --- QUANTIDADES POR CADA ATRIBUTO ---

    def family_history_amount(self):
        return self.count_by_attribute('family_history', 1)

    def treatment_amount(self):
        return self.count_by_attribute('treatment', 1)

    def benefits_amount(self):
        return self.count_by_attribute('benefits', 1)

    def care_options_amount(self):
        return self.count_by_attribute('care_options', 1)

    def anonymity_amount(self):
        return self.count_by_attribute('anonymity', 1)

    def leave_amount(self):
        return self.count_by_attribute("leave", ['Very easy', 'Somewhat easy'])

    def mental_health_consequence_amount(self):
        return self.count_by_attribute('mental_health_consequence', 1)

    def coworkers_amount(self):
        return self.count_by_attribute("coworkers", 1)
    
    def supervisor_amount(self):
        return self.count_by_attribute("supervisor", 1)

    def remote_amount(self):
        return self.count_by_attribute("remote_work", 1)

# --- DISTRIBUIÇÃO POR CADA ATRIBUTO ---

    def distribution_by_age(self):
       
        age_groups = {
            '18 - 25': 0,
            '26 - 35': 0,
            '36 - 45': 0,
            '46 - 55': 0,
            '56+': 0
        }

        for participant in self.participants:   

            try:
                age = int(participant.Age)
            except (ValueError, TypeError):
                continue

            if age <= 25:
                age_groups['18 - 25'] += 1
            elif age <= 35:
                age_groups['26 - 35'] += 1
            elif age <= 45:
                age_groups['36 - 45'] += 1
            elif age <= 55:
                age_groups['46 - 55'] += 1
            elif age >= 56:
                age_groups['56+'] += 1

        return self._format_table(age_groups, sort_desc=False)

    def distribution_by_gender(self):
        return self.group_by_attribute('Gender')

    def distribution_by_country(self, limit=10): # o limit vai pegar os 10 primeiros países com mais respostas
        return self.group_by_attribute('Country', limit=limit)

    def distribution_by_state(self):   
        return self.group_by_attribute('state') 

    def distribution_by_family_history(self):   
        return self.group_by_attribute('family_history')    

    def distribution_by_treatment(self):
        return self.group_by_attribute('treatment') 

    def distribution_by_benefits(self):
        return self.group_by_attribute('benefits')

    def distribution_by_care_options(self): 
        return self.group_by_attribute('care_options')

    def distribution_by_anonymity(self):
        return self.group_by_attribute('anonymity')

    def distribution_by_leave(self):
        return self.group_by_attribute('leave')

    def distribution_by_coworkers(self):    
        return self.group_by_attribute('coworkers')

    def distribution_by_supervisor(self):
        return self.group_by_attribute('supervisor')

    def distribution_by_comp_size(self):
        return self.group_by_attribute('no_employees')

    def distribution_by_remote_work(self):
        return self.group_by_attribute('remote_work')

    def distribution_by_self_employed(self):
        return self.group_by_attribute('self_employed')

    def distribution_by_tech_company(self):
        return self.group_by_attribute('tech_company')


# --- ANÁLISES DE SUPORTE E ABERTURA ---    

    def calculate_index(self, strategy: AnalysisStrategy):
        raw_results = strategy.analyze(self.participants)   
        return self._format_table(raw_results, sort_desc=False)

    # "atalhos" para a chamada da análise de suporte percebido e abertura percebida 
    def perceived_support(self): 
        return self.calculate_index(PerceivedSupportAnalysis())

    def perceived_openness(self):
        return self.calculate_index(PerceivedOpennessAnalysis())

