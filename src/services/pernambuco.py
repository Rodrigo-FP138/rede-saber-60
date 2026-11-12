from services.dados_demograficos import DemografiaAPI

def analisar_dados_pernambuco():
    api = DemografiaAPI()
    
    print("=== DADOS DO ESTADO DE PERNAMBUCO (PE) ===\n")

    # 1. Informações Gerais (Agora usando a API do próprio IBGE)
    print("1. Informações Gerais (IBGE Localidades):")
    dados_pe = api.obter_info_estado_ibge("PE") # <- Nome do método atualizado
    
    if dados_pe:
        print(f"Nome do Estado: {dados_pe.get('nome')}")
        print(f"Região: {dados_pe.get('regiao', {}).get('nome')}")
    else:
        print("Não foi possível carregar os dados gerais.")
        
    print("-" * 40)

    # 2. População por Faixa Etária (Crianças e Velhos)
    print("2. Recorte Etário (Censo 2022 - IBGE):")
    
    # O ID de Pernambuco no IBGE é 26
    df_idades = api.obter_populacao_por_idade_censo_2022(uf_id="26")
    
    if not df_idades.empty:
        # Pega as primeiras linhas (Crianças de 0 a 14 anos)
        criancas = df_idades.head(3)
        print("\nPopulação Infantil:")
        print(criancas.to_string(index=False))
        
        # Pega as últimas linhas (Idosos acima de 60 anos)
        idosos = df_idades.tail(5)
        print("\nPopulação Idosa:")
        print(idosos.to_string(index=False))
    else:
        print("Dados de faixa etária não encontrados.")
        
    print("-" * 40)

if __name__ == "__main__":
    analisar_dados_pernambuco()