import pandas as pd
from people import Participant

# --- VAI LER, TRATAR E PADRONIZAR DADOS ---

class SurveyReader:
    
    def __init__(self, file_path):
        self.file_path = file_path
        self.total_read = 0
        self.total_valid = 0
        self.total_invalid = 0

# --- TRATAMENTO DE VALORES QUE FALTAM ---

    def _treat_missing_values(self, df):
        treat_data = {
        'state': 'Not specified',
        'self_employed': 'Not specified',
        'work_interfere': 'Not specified',
        'comments': 'No comment'
        }

        df.fillna(value = treat_data, inplace=True)
        return df

# --- TRATAMENTO DE UM INTERVALO VÁLIDO DE IDADE ---

    def _treat_age(self, df):
        df['Age'] = pd.to_numeric(df['Age'], errors = 'coerce')
        invalid_age = ~df['Age'].between(18, 100)
        median_age = df.loc[df['Age'].between(18, 100), 'Age'].median()

        df.loc[invalid_age, 'Age'] = median_age
        return df
    
# --- PADRONIZAÇÃO DAS RESPOSTAS PARA GÊNERO ---

    def _treat_gender(self, df):
        treat_gender = {
        'Female': 'Female',
        'female': 'Female',
        'Cis Female': 'Female',
        'F': 'Female',
        'Woman': 'Female',
        'f': 'Female',
        'Femake': 'Female',
        'woman': 'Female',
        'Female ': 'Female',
        'cis-female/femme': 'Female',
        'Female (cis)': 'Female',
        'femail': 'Female',

        'M': 'Male',
        'Male': 'Male',
        'male': 'Male',
        'm': 'Male',
        'Male-ish': 'Male',
        'maile': 'Male',
        'something kinda male?': 'Male',
        'Cis Male': 'Male',
        'Mal': 'Male',
        'Male (CIS)': 'Male',
        'Make': 'Male',
        'Guy (-ish) ^_^': 'Male',
        'male leaning androgynous': 'Male',
        'Male ': 'Male',
        'Man': 'Male',
        'msle': 'Male',
        'Mail': 'Male',
        'cis male': 'Male',
        'Malr': 'Male',
        'Cis Man': 'Male',
        'ostensibly male, unsure what that really means': 'Male',

        'Trans-female': 'Other',
        'queer/she/they': 'Other',
        'non-binary': 'Other',
        'Nah': 'Other',
        'All': 'Other',
        'Enby': 'Other',
        'fluid': 'Other',
        'Genderqueer': 'Other',
        'Androgyne': 'Other',
        'Agender': 'Other',
        'Trans woman': 'Other',
        'Neuter': 'Other',
        'Female (trans)': 'Other',
        'queer': 'Other',
        'A little about you': 'Other',
        'p': 'Other'
        }

        df['Gender'] = df['Gender'].replace(treat_gender)
        return df

# --- TRATAMENTO DE CAMPOS QUE FORAM SUBSTITUÍDOS POR DATA ---

    def _treat_no_employees(self, df):
        treat_no_employees = {
            '01/mai': '1-5',
            'jun/25': '6-25'
        }

        df['no_employees'] = df['no_employees'].replace(treat_no_employees)
        return df

# --- VALIDAÇÃO DOS CAMPOS ---

    def _validate_records(self, df):
            columns_yes_no = ['family_history', 'treatment', 'remote_work', 'self_employed', 'tech_company', 'obs_consequence'] 
            columns_yes_no_maybe = ['mental_health_consequence', 'phys_health_consequence', 'mental_health_interview', 'phys_health_interview']
            columns_yes_no_dontknow = ['benefits', 'wellness_program', 'seek_help', 'anonymity', 'mental_vs_physical']
            columns_yes_no_some = ['coworkers', 'supervisor']

            valid_options_work_interfere = ['Often', 'Rarely', 'Never', 'Sometimes', 'Not specified']
            valid_options_employees = ['1-5', '6-25', '26-100', '100-500', '500-1000', 'More than 1000']
            valid_options_leave = ["Somewhat easy", "Don't know", "Somewhat difficult", "Very difficult", "Very easy"]
            valid_options_care = ['Yes', 'No', 'Not sure']
            valid_options_yes_no = ['Yes', 'No', 'Not specified']
            valid_options_yes_no_maybe = ['Yes', 'No', 'Maybe']
            valid_options_yes_no_dontknow = ['Yes', 'No', "Don't know"]
            valid_options_yes_no_some = ['Yes', 'No', 'Some of them']
            valid_options_gender = ['Female', 'Male', 'Other']

            error_yes_no = (~df[columns_yes_no].isin(valid_options_yes_no)).any(axis = 1)
            error_yes_no_maybe = (~df[columns_yes_no_maybe].isin(valid_options_yes_no_maybe)).any(axis = 1)
            error_yes_no_dontknow = (~df[columns_yes_no_dontknow].isin(valid_options_yes_no_dontknow)).any(axis = 1)
            error_yes_no_some = (~df[columns_yes_no_some].isin(valid_options_yes_no_some)).any(axis = 1)
            error_work_interfere = ~df['work_interfere'].isin(valid_options_work_interfere)
            error_employees = ~df['no_employees'].isin(valid_options_employees)
            error_leave = ~df['leave'].isin(valid_options_leave)
            error_care = ~df['care_options'].isin(valid_options_care)
            error_gender = ~df['Gender'].isin(valid_options_gender)

            all_invalid_lines = (error_yes_no | error_yes_no_maybe | error_yes_no_dontknow | error_yes_no_some | error_work_interfere | error_employees | error_leave | error_care | error_gender) 

            self.total_read = len(df)
            self.total_invalid = int(all_invalid_lines.sum())
            self.total_valid = self.total_read - self.total_invalid

# --- PADRONIZAÇÃO PARA PAÍS E ESTADO ---
    def _treat_locations(self, df):
        df['Country'] = df['Country'].str.strip()
        df['state'] = df['state'].str.strip().str.upper() # sigla em maiusculo 
        return df

# --- CARREGAMENTO DOS DADOS ACESSADOS NOS DEMAIS MÓDULOS ---
    
    def load_data(self):
        with open(self.file_path, mode='r', encoding='utf-8') as file:
            survey_db = pd.read_csv(file, sep = ';')
            
        survey_db = self._treat_missing_values(survey_db)
        survey_db = self._treat_age(survey_db)
        survey_db = self._treat_gender(survey_db)
        survey_db = self._treat_no_employees(survey_db)
        survey_db = self._treat_locations(survey_db)

        self._validate_records(survey_db)

        participants = []

        for _, row in survey_db.iterrows():
            participant = Participant(row.to_dict())
            participants.append(participant)
        return participants
            
