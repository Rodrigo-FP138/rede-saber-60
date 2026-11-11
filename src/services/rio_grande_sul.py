# projeto_rs.py

# Importa a classe do arquivo que você criou anteriormente
from dados_demograficos import DemografiaAPI

def analisar_dados_rio_grande_do_sul():
    # Inicializa a API
    api = DemografiaAPI()
    
    print("=== DADOS DO ESTADO DO RIO GRANDE DO SUL (RS) ===\n")

    # 1. Informações Gerais via BrasilAPI (usando a sigla RS)
    print("1. Informações Gerais (BrasilAPI):")
    dados_uf = api.obter_info_estado_brasilapi("RS")
    
    if dados_uf:
        print(f"Nome do Estado: {dados_uf.get('nome')}")
        print(f"Região: {dados_uf.get('regiao', {}).get('nome')}")
    else:
        print("Não foi possível carregar os dados gerais.")
        
    print("-" * 40)

    # 2. População Total via Censo 2022 (IBGE)
    print("2. População (Censo 2022 - IBGE):")
    
    # Puxa o DataFrame com todos os estados
    df_populacao = api.obter_populacao_censo_2022()
    
    # Filtra apenas a linha onde a coluna 'estado' é 'Rio Grande do Sul'
    df_rs = df_populacao[df_populacao['estado'] == 'Rio Grande do Sul']
    
    if not df_rs.empty:
        # Pega o valor da coluna 'populacao_total' daquela linha
        total_habitantes = df_rs.iloc[0]['populacao_total']
        
        # Formata o número com pontos para facilitar a leitura
        populacao_formatada = f"{total_habitantes:,.0f}".replace(",", ".")
        print(f"População Total: {populacao_formatada} habitantes")
    else:
        print("Dados de população não encontrados para o Rio Grande do Sul.")
        
    print("-" * 40)

# Executa a função
if __name__ == "__main__":
    analisar_dados_rio_grande_do_sul()