# projeto_pe.py

# Importa a classe do arquivo que você criou anteriormente
from dados_demograficos import DemografiaAPI

def analisar_dados_pernambuco():
    # Inicializa a API
    api = DemografiaAPI()
    
    print("=== DADOS DO ESTADO DE PERNAMBUCO (PE) ===\n")

    # 1. Informações Gerais via BrasilAPI (usando a sigla PE)
    print("1. Informações Gerais (BrasilAPI):")
    dados_pe = api.obter_info_estado_brasilapi("PE")
    
    if dados_pe:
        print(f"Nome do Estado: {dados_pe.get('nome')}")
        print(f"Região: {dados_pe.get('regiao', {}).get('nome')}")
    else:
        print("Não foi possível carregar os dados gerais.")
        
    print("-" * 40)

    # 2. População Total via Censo 2022 (IBGE)
    print("2. População (Censo 2022 - IBGE):")
    
    # Puxa o DataFrame com todos os estados
    df_populacao = api.obter_populacao_censo_2022()
    
    # Filtra apenas a linha onde a coluna 'estado' é 'Pernambuco'
    df_pe = df_populacao[df_populacao['estado'] == 'Pernambuco']
    
    if not df_pe.empty:
        # Pega o valor da coluna 'populacao_total' daquela linha
        total_habitantes = df_pe.iloc[0]['populacao_total']
        
        # Formata o número com pontos para facilitar a leitura (ex: 9.058.155)
        populacao_formatada = f"{total_habitantes:,.0f}".replace(",", ".")
        print(f"População Total: {populacao_formatada} habitantes")
    else:
        print("Dados de população não encontrados para Pernambuco.")
        
    print("-" * 40)

# Executa a função
if __name__ == "__main__":
    analisar_dados_pernambuco()