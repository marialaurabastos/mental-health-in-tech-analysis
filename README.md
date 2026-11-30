# Mental Health in Tech Analysis

Sistema desenvolvido em Python para leitura, saneamento, filtragem e análise estatística da base de dados **Mental Health in Tech Survey (2014)**. O projeto refatora uma abordagem procedural para uma arquitetura modular em **Programação Orientada a Objetos (POO)** utilizando o padrão de projeto comportamental **Strategy**[cite: 1, 2].

> **Nota Ética e Metodológica:** Este sistema possui fins exclusivamente educacionais e analíticos. Todos os dados são processados de forma agregada. As métricas e classificações representam apenas percepções registradas na amostra de 2014 e não constituem diagnóstico médico ou avaliação psicológica individual[cite: 2].

---

## Arquitetura do Projeto

O código foi desacoplado em módulos com responsabilidades bem definidas, aplicando o Princípio da Responsabilidade Única (SRP) e o Princípio Aberto/Fechado (OCP):

* **`people.py` (`Participant`)**: Encapsula os atributos de cada respondente (demografia, contexto corporativo e percepções) em objetos.
* **`reader.py` (`SurveyReader`)**: Camada de ingestão e *data cleaning*. Realiza imputação de nulos, correção de datas formatadas incorretamente, padronização de texto livre (como variações de gênero) e tratamento de *outliers* de idade (substituindo valores fora da faixa 18–100 pela mediana de 31 anos).
* **`strategies.py` (`AnalysisStrategy`)**: Implementação do **Padrão Strategy**. Define uma interface abstrata (`analyze(participants)`) para cálculos de índices ponderados, permitindo adicionar novas regras de negócio sem modificar o núcleo analítico:
  * `PerceivedSupportAnalysis`: Calcula o **Índice de Suporte Percebido** (amparo institucional, benefícios e licença médica).
  * `PerceivedOpennessAnalysis`: Calcula o **Índice de Abertura no Trabalho** (segurança psicológica e facilidade de diálogo).
* **`analysis.py` (`SurveyAnalysis`)**: Motor estatístico responsável por agrupamentos, filtros dinâmicos por subgrupos, cruzamento multidimensional de variáveis, ordenação multinível e busca textual em comentários abertos.
* **`main.py`**: Interface CLI interativa com menus de navegação e exportação de relatório consolidado (`mental_health_report.txt`).

---

## Principais Insights da Base (N = 1.259)

* **Perfil da Amostra:** Média de idade de **32,1 anos**, com predominância masculina (**79,0%**) e forte concentração nos Estados Unidos (**59,7%**) e Reino Unido (**14,7%**).
* **Saúde Mental e Tratamento:** **50,6%** dos participantes já buscaram acompanhamento profissional, e **39,1%** relatam histórico familiar.
* **Lacuna de Suporte Institucional:** Embora **37,9%** afirmem ter benefícios de saúde mental, **62,4%** da amostra se enquadra na faixa de **Baixo Suporte Percebido**, evidenciando desconhecimento sobre como acionar licenças médicas e recursos internos.
* **Diálogo no Trabalho:** O índice de abertura apresentou distribuição equilibrada (**34,9%** Alta Abertura, **32,0%** Intermediária e **33,0%** Baixa), revelando que o receio de consequências negativas na carreira (**23,2%**) ainda é uma barreira relevante.

---

## Estrutura de Pastas

```text
mental-health-in-tech-analysis/
├── analysis.py                 # Motor estatístico, agrupamentos, filtros e cruzamentos
├── main.py                     # Interface CLI interativa e exportação do relatório
├── people.py                   # Modelo de domínio (classe Participant)
├── reader.py                   # Camada de ingestão, limpeza e validação do CSV
├── strategies.py               # Implementação do padrão Strategy (índices ponderados)
├── survey.csv                  # Base de dados original separada por ponto e vírgula
├── mental_health_report.txt    # Relatório consolidado gerado pela aplicação (opção F)
├── requirements.txt            # Dependências do projeto (pandas)
└── README.md                   # Documentação do projeto
```

---

## Como Executar

1. **Clone o repositório:**
   ```bash
   git clone [https://github.com/marialaurabastos/mental-health-in-tech-analysis.git](https://github.com/marialaurabastos/mental-health-in-tech-analysis.git)
   cd mental-health-in-tech-analysis
2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
3. **Execute a instalação:**
   (Certifique-se de que o arquivo survey.csv separado por ; esteja na raiz do projeto)[cite: 2]
   ```bash
   python main.py

---

## Contexto Acadêmico
Projeto desenvolvido por Maria Laura Cardoso Bastos como trabalho final da disciplina de Desenvolvimento de Sistemas Aplicados na Universidade Federal de Lavras (UFLA)[cite: 2].
   
