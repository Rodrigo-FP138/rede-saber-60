"""
Módulo para consumo de APIs públicas demográficas (IBGE, BrasilAPI, INEP).
Permite reutilização dos dados de crianças e idosos em outros scripts.
"""

from typing import Dict, Any, Optional
import requests
import pandas as pd


class DemografiaAPI:
    """Classe responsável por consultar dados demográficos por Estado (UF)."""

    BASE_IBGE_AGREGADOS = "https://servicodados.ibge.gov.br/api/v3/agregados"
    BASE_IBGE_LOCALIDADES = "https://servicodados.ibge.gov.br/api/v1/localidades"
    BASE_BRASIL_API = "https://brasilapi.com.br/api"

    def __init__(self, timeout: int = 15):
        """
        Inicializa o cliente da API.
        
        :param timeout: Tempo limite para resposta da requisição em segundos.
        """
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "ProjetoAcademico/1.0 (Faculdade)"
        })

    def obter_estados(self) -> pd.DataFrame:
        """
        Retorna a lista de todos os estados brasileiros com siglas e IDs.
        """
        url = f"{self.BASE_IBGE_LOCALIDADES}/estados"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            dados = response.json()
            
            df = pd.DataFrame(dados)
            return df[["id", "sigla", "nome"]]
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar estados: {err}")
            return pd.DataFrame()

    def obter_populacao_censo_2022(self, retornar_dataframe: bool = True) -> Any:
        """
        Busca a população total por Estado (UF) do Censo 2022 (IBGE Agregado 9514).
        
        :param retornar_dataframe: Se True, retorna pandas DataFrame. Se False, retorna JSON bruto.
        """
        # Tabela 9514 - Variável 93 (População residente) por N3 (UF - todas)
        url = f"{self.BASE_IBGE_AGREGADOS}/9514/periodos/2022/variaveis/93?localidades=N3[all]"
        
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            dados = response.json()

            if not retornar_dataframe:
                return dados

            # Tratamento da estrutura aninhada do IBGE SIDRA
            resultados = []
            for item in dados[0]["resultados"]:
                for serie in item["series"]:
                    estado_nome = serie["localidade"]["nome"]
                    estado_id = serie["localidade"]["id"]
                    populacao = list(serie["serie"].values())[0]
                    
                    resultados.append({
                        "uf_id": estado_id,
                        "estado": estado_nome,
                        "populacao_total": int(populacao) if populacao.isdigit() else 0
                    })

            return pd.DataFrame(resultados)

        except (requests.RequestException, IndexError, KeyError) as err:
            print(f"[ERRO] Falha ao processar Censo IBGE: {err}")
            return pd.DataFrame() if retornar_dataframe else {}

    def obter_info_estado_brasilapi(self, uf_sigla: str) -> Dict[str, Any]:
        """
        Obtém informações básicas socioeconômicas/geográficas de uma UF específica via BrasilAPI.
        
        :param uf_sigla: Sigla do estado (ex: 'SP', 'RJ', 'BA').
        """
        url = f"{self.BASE_BRASIL_API}/ibge/uf/v1/{uf_sigla.upper()}"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar dados da UF {uf_sigla} na BrasilAPI: {err}")
            return {}


# Bloco de teste caso o arquivo seja executado diretamente
if __name__ == "__main__":
    print("Testando o módulo DemografiaAPI...")
    api = DemografiaAPI()

    print("\n--- Teste 1: Lista de Estados ---")
    df_estados = api.obter_estados()
    print(df_estados.head())

    print("\n--- Teste 2: População Censo 2022 (Primeiras 5 UFs) ---")
    df_pop = api.obter_populacao_censo_2022()
    print(df_pop.head())