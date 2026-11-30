import time
from analysis import SurveyAnalysis
from reader import SurveyReader

reader = SurveyReader('survey.csv')
participants_list = reader.load_data()
analysis = SurveyAnalysis(participants_list)

running_main = True
while running_main:

    print('''=============================================================
               MENTAL HEALTH IN TECH ANALYSIS
=============================================================
        
[A] - Estatísticas Gerais
[B] - Consultar Dados
[C] - Filtrar Dados
[D] - Classificações por Regras e Índices
[E] - Ordenação Multinível
[F] - Exportar Relatório Consolidado
[G] - Sair do Sistema''')

    option = input('\nEscolha uma opção: ').upper()

    if option == 'A':

        print(f'''==================================================
RELATÓRIO: MENTAL HEALTH IN TECH SURVEY      
==================================================

--- VALIDAÇÃO E LEITURA ---

Dados lidos: {reader.total_read}
Dados válidos: {reader.total_valid}
Dados inválidos: {reader.total_invalid}

--- ESTATÍSTICAS GERAIS ---

Total de participantes: {len(participants_list)}
Média de idade dos participantes: {analysis.average_age():.1f} anos

--- DISTRIBUIÇÃO POR PAÍS (Top 10) ---
{analysis.distribution_by_country()}

--- DISTRIBUIÇÃO POR GÊNERO ---
{analysis.distribution_by_gender()}

--- DISTRIBUIÇÃO POR FAIXA ETÁRIA ---
{analysis.distribution_by_age()}

--- TAMANHO DA ORGANIZAÇÃO ---
{analysis.distribution_by_comp_size()}

--- MODELO DE TRABALHO ---
Yes: trabalham remotamente
No: não trabalham remotamente
{analysis.distribution_by_remote_work()}

--- TRABALHO AUTÔNOMO ---
Yes: são autônomos  
No: não são autônomos
{analysis.distribution_by_self_employed()}

--- SETOR DE ATUAÇÃO ---
Yes: atuam em empresas de tecnologia
No: não atuam em empresas de tecnologia
{analysis.distribution_by_tech_company()}

--- TÊM HISTÓRICO FAMILIAR ---
Total: {analysis.family_history_amount()}
Porcentagem: {analysis.percentage_by_attribute('family_history'):.1f}%

--- BUSCARAM POR TRATAMENTO ---
Total: {analysis.treatment_amount()}
Porcentagem: {analysis.percentage_by_attribute('treatment'):.1f}%

--- POSSUEM BENEFÍCIOS E RECURSOS ---
Total: {analysis.benefits_amount()}
Porcentagem: {analysis.percentage_by_attribute('benefits'):.1f}%

--- PERCEPÇÃO SOBRE ANONIMATO ---
Total: {analysis.anonymity_amount()}
Porcentagem: {analysis.percentage_by_attribute('anonymity'):.1f}%

--- POSSUEM POSSIBILIDADE DE AFASTAMENTO MÉDICO ---
Total: {analysis.leave_amount()}
Porcentagem: {analysis.percentage_by_attribute('leave', ['Very easy', 'Somewhat easy']):.1f}%

--- TÊM RECEIO DAS CONSEQUÊNCIAS NEGATIVAS NA CARREIRA AO ABORDAR O TEMA ---
Total: {analysis.mental_health_consequence_amount()}
Porcentagem: {analysis.percentage_by_attribute('mental_health_consequence'):.1f}%

--- ÍNDICE DE SUPORTE PERCEBIDO ---
{analysis.perceived_support()}

--- ÍNDICE DE ABERTURA NO TRABALHO ---
{analysis.perceived_openness()}

======================================================================================''')

        input("\nPressione Enter para continuar...")

    elif option == 'B':

        running_search = True
        while running_search:

            print('''=============================================================
                      CONSULTAR DADOS
=============================================================
                    
[1] - Dados geográficos e Demográficos
[2] - Contexto Profissional e Organizacional
[3] - Histórico e Acompanhamento
[4] - Recursos e Percepções do Ambiente de Trabalho
[0] - Voltar''')

            option_category = input('\nEscolha uma opção: ').upper()

            if option_category == '1':

                running_filter = True   

                while running_filter:

                    print('''=============================================================
         CONSULTAR DADOS GEOGRÁFICOS E DEMOGRÁFICOS
=============================================================
                                                
[1] - País
[2] - Estado
[3] - Faixa etária
[4] - Gênero
[0] - Voltar''')
                        
                    option_item = input('\nEscolha uma opção: ').upper()

                    if option_item == '1':
                        print('\nDistribuição por país:')
                        print(analysis.distribution_by_country())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '2':
                        print('\nDistribuição por estado:')
                        print(analysis.distribution_by_state())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '3': 
                        print('\nDistribuição por faixa etária:')
                        print(analysis.distribution_by_age())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '4':
                        print('\nDistribuição por gênero:')
                        print(analysis.distribution_by_gender())   

                        input("\nPressione Enter para continuar...")

                    elif option_item == '0':
                        print('Voltando...')
                        time.sleep(1)
                        running_filter = False

                    else:
                        print('Opção inválida!')
                        time.sleep(1)    

            elif option_category == '2':  

                running_filter = True   
                while running_filter: 

                    print('''=============================================================
    CONSULTAR DADOS CONTEXTO PROFISSIONAL E ORGANIZACIONAL
=============================================================
                                                
[1] - Tamanho da organização
[2] - Modelo de trabalho
[3] - Trabalho autônomo
[4] - Setor de atuação (tech ou não)
[0] - Voltar''')
                        
                    option_item = input('\nEscolha uma opção: ').upper()

                    if option_item == '1':
                        print('\nDistribuição por tamanho da organização:')
                        print(analysis.distribution_by_comp_size())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '2':
                        print('\nDistribuição por modelo de trabalho:')
                        print(analysis.distribution_by_remote_work()) 

                        input("\nPressione Enter para continuar...")

                    elif option_item == '3': 
                        print('\nDistribuição por trabalho autônomo:')
                        print(analysis.distribution_by_self_employed())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '4':
                        print('\nDistribuição por setor de atuação (tech ou não):')
                        print(analysis.distribution_by_tech_company())  

                        input("\nPressione Enter para continuar...")

                    elif option_item == '0':
                        print('Voltando...')
                        time.sleep(1)
                        running_filter = False  

            elif option_category == '3':

                running_filter = True   
                while running_filter:

                    print('''=============================================================
         CONSULTAR DADOS HISTÓRICO E ACOMPANHAMENTO
=============================================================
                                                
[1] - Histórico familiar
[2] - Busca por tratamento
[0] - Voltar''')
                        
                    option_item = input('\nEscolha uma opção: ').upper()

                    if option_item == '1':
                        print('\nDistribuição por histórico familiar:')
                        print(analysis.distribution_by_family_history())    

                        input("\nPressione Enter para continuar...")

                    elif option_item == '2': 
                        print('\nDistribuição por busca por tratamento:')
                        print(analysis.distribution_by_treatment())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '0': 
                        print('Voltando...')
                        time.sleep(1)
                        running_filter = False

                    else:
                        print('Opção inválida!')
                        time.sleep(1)

            elif option_category == '4':

                running_filter = True   
                while running_filter:

                    print('''=============================================================
CONSULTAR DADOS RECURSOS E PERCEPÇÕES DO AMBIENTE DE TRABALHO
=============================================================
                                                
[1] - Possuem benefícios e recursos
[2] - Conhecimento das opções de cuidado
[3] - Percepção sobre anonimato
[4] - Possibilidade de afastamento médico
[5] - Disposição para conversar sobre saúde mental com colegas
[6] - Disposição para conversar sobre saúde mental com supervisores
[0] - Voltar''')
                        
                    option_item = input('\nEscolha uma opção: ').upper()

                    if option_item == '1':   
                        
                        print('\nDistribuição por benefícios e recursos:')
                        print(analysis.distribution_by_benefits())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '2':
                        print('\nDistribuição por conhecimento das opções de cuidado:')
                        print(analysis.distribution_by_care_options())  

                        input("\nPressione Enter para continuar...")

                    elif option_item == '3':     
                        print('\nDistribuição por percepção sobre anonimato:')
                        print(analysis.distribution_by_anonymity())

                        input("\nPressione Enter para continuar...")

                    elif option_item == '4':
                        print('\nDistribuição por possibilidade de afastamento médico:')
                        print(analysis.distribution_by_leave())   

                        input("\nPressione Enter para continuar...")

                    elif option_item == '5':
                        print('\nDistribuição por disposição para conversar sobre saúde mental com colegas:')
                        print(analysis.distribution_by_coworkers()) 

                        input("\nPressione Enter para continuar...") 

                    elif option_item == '6':
                        print('\nDistribuição por disposição para conversar sobre saúde mental com supervisores:')
                        print(analysis.distribution_by_supervisor()) 

                        input("\nPressione Enter para continuar...")

                    elif option_item == '0': 
                        print('Voltando...')
                        time.sleep(1)
                        running_filter = False

                    else:   
                        print('Opção inválida!')
                        time.sleep(1)

            elif option_category == '0': 

                print('Voltando...')
                time.sleep(1)
                running_search = False

            else:
                print('Opção inválida!')
                time.sleep(1)   

    elif option == 'C':

        running_filter = True
        while running_filter:

            print('''=============================================================
                            FILTRAR 
=============================================================
Escolha o atributo para filtrar:
[1] - Gênero (Gender)
[2] - País (Country)
[3] - Modelo de Trabalho (remote_work)
[4] - Setor Tech (tech_company)
[5] - Histórico Familiar (family_history)
[6] - Pesquisar nos Comentários
[0] - Voltar''')

            chosen_attribute = input('\nEscolha uma opção: ').strip()

            if chosen_attribute in ['1', '2', '3', '4', '5']:

                if chosen_attribute == '1':
                    field_name = 'Gender'
                    hint = 'Opções comuns: Male, Female, Other'

                elif chosen_attribute == '2':
                    field_name = 'Country'
                    hint = 'Exemplos: United States, United Kingdom, Brazil'

                elif chosen_attribute == '3':
                    field_name = 'remote_work'
                    hint = 'Opções: Yes, No'

                elif chosen_attribute == '4':
                    field_name = 'tech_company'
                    hint = 'Opções: Yes, No'

                elif chosen_attribute == '5':
                    field_name = 'family_history'
                    hint = 'Opções: Yes, No'

                print(f'\n{hint}')
                filter_value = input(f"Digite o valor exato para '{field_name}': ").strip()

                filtered_participants = analysis.filter_by_attribute(field_name, filter_value)

                if not filtered_participants:
                    print(f"\nNenhum participante encontrado com {field_name} = '{filter_value}'.")
                else:
                    subgroup_analysis = SurveyAnalysis(filtered_participants)

                    print(f'''=============================================================
                 ESTATÍSTICAS CONSOLIDADAS: {field_name} = {filter_value}
=============================================================
Total de participantes no subgrupo (N): {len(filtered_participants)}
Média de idade: {subgroup_analysis.average_age():.1f} anos

--- BUSCA POR TRATAMENTO NO SUBGRUPO ---
Total: {subgroup_analysis.treatment_amount()}
Porcentagem: {subgroup_analysis.percentage_by_attribute('treatment'):.1f}%

--- OFERTA DE BENEFÍCIOS NO SUBGRUPO ---
Total: {subgroup_analysis.benefits_amount()}
Porcentagem: {subgroup_analysis.percentage_by_attribute('benefits'):.1f}%

--- RECEIO DE CONSEQUÊNCIAS NA CARREIRA ---
Total: {subgroup_analysis.mental_health_consequence_amount()}
Porcentagem: {subgroup_analysis.percentage_by_attribute('mental_health_consequence'):.1f}%

--- ÍNDICE DE SUPORTE PERCEBIDO ---
{subgroup_analysis.perceived_support()}
=============================================================''')

                input("\nPressione Enter para continuar...")

            elif chosen_attribute == '6':
                print('''=============================================================
                 PESQUISAR NOS COMENTÁRIOS
=============================================================
Digite uma palavra ou termo para buscar nos comentários abertos.
Exemplos de busca: anxiety, depression, culture, manager, insurance''')

                search_term = input('\nTermo de busca (ou [0] para voltar): ').strip()

                if search_term == '0':
                    print('Voltando...')
                    time.sleep(1)
                elif not search_term:
                    print('Termo de busca vazio!')
                    time.sleep(1)
                else:
                    print(f"\nPesquisando por '{search_term}'...")
                    time.sleep(0.5)

                    results = analysis.search_comments(search_term)

                    print(f'''
=============================================================
RESULTADOS DA BUSCA: '{search_term}'
=============================================================
Total de comentários encontrados: {len(results)}
''')

                    if results:
                        for i, comment in enumerate(results, start=1):
                            print(f"[{i}] \"{comment}\"\n")
                    else:
                        print("Nenhum comentário contém o termo pesquisado.")

                    input("\nPressione Enter para continuar...")

            elif chosen_attribute == '0':
                print('Voltando...')
                time.sleep(1)
                running_filter = False

            else:
                print('Opção inválida!')
                time.sleep(1)

    elif option == 'D':

        running_classification = True
        while running_classification:
                
            print('''===================================================================
                           CLASSIFICAÇÕES
===================================================================
                
[1] - Indice de Suporte Percebido
[2] - Índice de Abertura no Trabalho
[3] - Demais Análises
[0] - Voltar''')

            option_class = input('\nEscolha uma opção: ').upper()

            if option_class == '1':
                print('\nDistribuição por índice de suporte percebido:')
                print(analysis.perceived_support()) 

                input("\nPressione Enter para continuar...")

            elif option_class == '2':     
                print('\nDistribuição por índice de abertura no trabalho:')
                print(analysis.perceived_openness())

                input("\nPressione Enter para continuar...")

            elif option_class == '3':
                print(f'''
--- RELAÇÃO ENTRE BUSCA POR TRATAMENTO E MODELO DE TRABALHO ---
{analysis.compare_groups('remote_work', 'treatment')}

--- RELAÇÃO ENTRE BUSCA POR TRATAMENTO, BENEFÍCIOS E TRABALHO AUTÔNOMO ---
Trabalhadores autônomos que buscaram tratamento: 
{analysis.compare_groups('self_employed', 'benefits', 'treatment')}

--- RELAÇÃO ENTRE TRATAMENTO, POSSIBILIDADE DE AFASTAMENTO E TIPO DE EMPRESA ---
Trabalhadores de empresas Tech vs. Não-Tech que têm possibilidade de afastamento: 
{analysis.compare_groups('tech_company', 'treatment', 'leave')}

--- RELAÇÃO ENTRE DIÁLOGO COM COLEGAS VS. SUPERVISORES
{analysis.compare_groups('coworkers', 'supervisor')}

--- POSSIBILIDADE DE AFASTAMENTO POR TAMANHO DE EMPRESA ---
{analysis.compare_groups('no_employees', 'leave')}
''')
                
                input("\nPressione Enter para continuar...")

            elif option_class == '0':     
                print('Voltando...')
                time.sleep(1)
                running_classification = False

            else:
                print('Opção inválida!')
                time.sleep(1)       

    elif option == 'E':

        running_sort = True
        while running_sort:

            print('''=============================================================
                     ORDENAÇÃO MULTINÍVEL
=============================================================
Escolha a combinação de critérios para ordenação:
[1] - País (1º) e Idade (2º)
[2] - Gênero (1º) e Idade (2º)
[3] - Setor Tech (1º) e Tamanho da Empresa (2º)
[4] - Modelo de Trabalho (1º) e Busca por Tratamento (2º)
[0] - Voltar''')

            chosen_sort = input('\nEscolha uma opção: ').strip()

            if chosen_sort == '1':
                print('\nOrdenando por País e Idade...')
                print(analysis.multilevel_sort('Country', 'Age'))
                input("\nPressione Enter para continuar...")

            elif chosen_sort == '2':
                print('\nOrdenando por Gênero e Idade...')
                print(analysis.multilevel_sort('Gender', 'Age'))
                input("\nPressione Enter para continuar...")

            elif chosen_sort == '3':
                print('\nOrdenando por Setor Tech e Tamanho da Empresa...')
                print(analysis.multilevel_sort('tech_company', 'no_employees'))
                input("\nPressione Enter para continuar...")

            elif chosen_sort == '4':
                print('\nOrdenando por Modelo de Trabalho e Busca por Tratamento...')
                print(analysis.multilevel_sort('remote_work', 'treatment'))
                input("\nPressione Enter para continuar...")

            elif chosen_sort == '0':
                print('Voltando...')
                time.sleep(1)
                running_sort = False

            else:
                print('Opção inválida!')
                time.sleep(1)

    elif option == 'F':

        print('Gerando relatório em texto...')
        time.sleep(1)
        
        report_content = f'''==================================================
RELATÓRIO: MENTAL HEALTH IN TECH SURVEY      
==================================================

--- VALIDAÇÃO E LEITURA ---

Dados lidos: {reader.total_read}
Dados válidos: {reader.total_valid}
Dados inválidos: {reader.total_invalid}

--- ESTATÍSTICAS GERAIS ---

Total de participantes: {len(participants_list)}
Média de idade dos participantes: {analysis.average_age():.1f} anos

--- DISTRIBUIÇÃO POR PAÍS (Top 10) ---
{analysis.distribution_by_country()}

--- DISTRIBUIÇÃO POR GÊNERO ---
{analysis.distribution_by_gender()}

--- DISTRIBUIÇÃO POR FAIXA ETÁRIA ---
{analysis.distribution_by_age()}

--- TAMANHO DA ORGANIZAÇÃO ---
{analysis.distribution_by_comp_size()}

--- MODELO DE TRABALHO ---
Yes: trabalham remotamente
No: não trabalham remotamente
{analysis.distribution_by_remote_work()}

--- TRABALHO AUTÔNOMO ---
Yes: são autônomos  
No: não são autônomos
{analysis.distribution_by_self_employed()}

--- SETOR DE ATUAÇÃO ---
Yes: atuam em empresas de tecnologia
No: não atuam em empresas de tecnologia
{analysis.distribution_by_tech_company()}

--- TÊM HISTÓRICO FAMILIAR ---
Total: {analysis.family_history_amount()}
Porcentagem: {analysis.percentage_by_attribute('family_history'):.1f}%

--- BUSCARAM POR TRATAMENTO ---
Total: {analysis.treatment_amount()}
Porcentagem: {analysis.percentage_by_attribute('treatment'):.1f}%

--- POSSUEM BENEFÍCIOS E RECURSOS ---
Total: {analysis.benefits_amount()}
Porcentagem: {analysis.percentage_by_attribute('benefits'):.1f}%

--- PERCEPÇÃO SOBRE ANONIMATO ---
Total: {analysis.anonymity_amount()}
Porcentagem: {analysis.percentage_by_attribute('anonymity'):.1f}%

--- POSSUEM POSSIBILIDADE DE AFASTAMENTO MÉDICO ---
Total: {analysis.leave_amount()}
Porcentagem: {analysis.percentage_by_attribute('leave', ['Very easy', 'Somewhat easy']):.1f}%

--- TÊM RECEIO DAS CONSEQUÊNCIAS NEGATIVAS NA CARREIRA AO ABORDAR O TEMA ---
Total: {analysis.mental_health_consequence_amount()}
Porcentagem: {analysis.percentage_by_attribute('mental_health_consequence'):.1f}%

--- ÍNDICE DE SUPORTE PERCEBIDO ---
{analysis.perceived_support()}

--- ÍNDICE DE ABERTURA NO TRABALHO ---
{analysis.perceived_openness()}

--- RELAÇÃO ENTRE BUSCA POR TRATAMENTO E MODELO DE TRABALHO ---
{analysis.compare_groups('remote_work', 'treatment')}

--- RELAÇÃO ENTRE BUSCA POR TRATAMENTO, BENEFÍCIOS E TRABALHO AUTÔNOMO ---
{analysis.compare_groups('self_employed', 'benefits', 'treatment')}

--- RELAÇÃO ENTRE TRATAMENTO, POSSIBILIDADE DE AFASTAMENTO E TIPO DE EMPRESA ---
{analysis.compare_groups('tech_company', 'treatment', 'leave')}

--- RELAÇÃO ENTRE DIÁLOGO COM COLEGAS VS. SUPERVISORES ---
{analysis.compare_groups('coworkers', 'supervisor')}

--- POSSIBILIDADE DE AFASTAMENTO POR TAMANHO DE EMPRESA ---
{analysis.compare_groups('no_employees', 'leave')}
======================================================================================'''
        
        with open('mental_health_report.txt', 'w', encoding='utf-8') as file:
            file.write(report_content)
        
        print('Relatório gerado com sucesso!')
        input("\nPressione Enter para continuar...")

    elif option == 'G':
        print('\nSaindo do sistema... até logo!')
        time.sleep(1)
        running_main = False

    else:
        print('Opção inválida!')
        time.sleep(1)