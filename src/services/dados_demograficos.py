"""
Módulo para consumo de APIs públicas demográficas (IBGE e IPEADATA).
Permite reutilização dos dados de população, faixas etárias, nascimentos, óbitos e indicadores socioeconômicos.
"""

from typing import Dict, Any
import requests
import pandas as pd


class DemografiaAPI:
    """Classe responsável por consultar dados demográficos e sociais por Estado (UF)."""

    BASE_IBGE_AGREGADOS = "https://servicodados.ibge.gov.br/api/v3/agregados"
    BASE_IBGE_LOCALIDADES = "https://servicodados.ibge.gov.br/api/v1/localidades"
    BASE_IPEA = "http://www.ipeadata.gov.br/api/odata4"

    def __init__(self, timeout: int = 15):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "User-Agent": "ProjetoAcademico/1.0 (Faculdade)"
        })

    def obter_estados(self) -> pd.DataFrame:
        url = f"{self.BASE_IBGE_LOCALIDADES}/estados"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            df = pd.DataFrame(response.json())
            return df[["id", "sigla", "nome"]]
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar estados no IBGE: {err}")
            return pd.DataFrame()

    def obter_populacao_censo_2022(self, retornar_dataframe: bool = True) -> Any:
        url = f"{self.BASE_IBGE_AGREGADOS}/9514/periodos/2022/variaveis/93?localidades=N3[all]"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            dados = response.json()

            if not retornar_dataframe:
                return dados

            resultados = []
            for item in dados[0]["resultados"]:
                for serie in item["series"]:
                    resultados.append({
                        "uf_id": str(serie["localidade"]["id"]),
                        "estado": serie["localidade"]["nome"],
                        "populacao_total": int(list(serie["serie"].values())[0])
                    })
            return pd.DataFrame(resultados)
        except (requests.RequestException, IndexError, KeyError) as err:
            print(f"[ERRO] Falha ao processar Censo IBGE: {err}")
            return pd.DataFrame() if retornar_dataframe else {}

    def obter_info_estado_ibge(self, uf_sigla: str) -> Dict[str, Any]:
        url = f"{self.BASE_IBGE_LOCALIDADES}/estados/{uf_sigla.upper()}"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            dados = response.json()
            return {
                "nome": dados.get("nome"),
                "regiao": {"nome": dados.get("regiao", {}).get("nome")}
            }
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar dados gerais no IBGE: {err}")
            return {}

    def obter_populacao_por_idade_censo_2022(self, uf_id: str) -> pd.DataFrame:
        url = f"{self.BASE_IBGE_AGREGADOS}/9514/periodos/2022/variaveis/93?localidades=N3[{uf_id}]&classificacao=2[all]"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            resultados = []
            for item in response.json():
                faixa_etaria = list(item["classificacoes"][0]["categoria"].values())[0]
                if faixa_etaria == "Total":
                    continue
                for serie in item["resultados"][0]["series"]:
                    populacao = list(serie["serie"].values())[0]
                    resultados.append({
                        "Faixa Etária": faixa_etaria,
                        "População": int(populacao) if populacao.isdigit() else 0
                    })
            return pd.DataFrame(resultados)
        except (requests.RequestException, IndexError, KeyError) as err:
            print(f"[ERRO] Falha ao processar idades no IBGE: {err}")
            return pd.DataFrame()

    def obter_nascimentos_registro_civil(self, uf_id: str) -> pd.DataFrame:
        # Usando periodos/-1 para pegar o ano mais recente disponível e evitar erro 500
        url = f"{self.BASE_IBGE_AGREGADOS}/2605/periodos/-1/variaveis/116?localidades=N3[{uf_id}]"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            resultados = []
            for item in response.json()[0]["resultados"]:
                for serie in item["series"]:
                    resultados.append({
                        "Estado": serie["localidade"]["nome"],
                        "Nascimentos_Recente": int(list(serie["serie"].values())[0])
                    })
            return pd.DataFrame(resultados)
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar nascimentos no IBGE: {err}")
            return pd.DataFrame()

    def obter_obitos_registro_civil(self, uf_id: str) -> pd.DataFrame:
        # Usando periodos/-1 para pegar o ano mais recente disponível
        url = f"{self.BASE_IBGE_AGREGADOS}/2679/periodos/-1/variaveis/146?localidades=N3[{uf_id}]"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            resultados = []
            for item in response.json()[0]["resultados"]:
                for serie in item["series"]:
                    resultados.append({
                        "Estado": serie["localidade"]["nome"],
                        "Obitos_Recente": int(list(serie["serie"].values())[0])
                    })
            return pd.DataFrame(resultados)
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar óbitos no IBGE: {err}")
            return pd.DataFrame()

    def obter_esperanca_vida_ipeadata(self, uf_id: str) -> dict:
        # Usando o padrão $filter do OData e o uf_id numérico em vez da sigla
        url = f"{self.BASE_IPEA}/Valores?$filter=SERNOME eq 'ESPVIDA' and TERCODIGO eq '{uf_id}'"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            dados = response.json()
            if "value" in dados and len(dados["value"]) > 0:
                ultimo_dado = sorted(dados["value"], key=lambda x: x["VALDATA"], reverse=True)[0]
                return {
                    "indicador": "Esperança de Vida (Anos)",
                    "valor": float(ultimo_dado["VALVALOR"]),
                    "ano_referencia": ultimo_dado["VALDATA"][:4]
                }
            return {}
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar esperança de vida no IPEADATA: {err}")
            return {}

    def obter_renda_per_capita_ipeadata(self, uf_id: str) -> dict:
        # Usando o padrão $filter do OData e o uf_id numérico em vez da sigla
        url = f"{self.BASE_IPEA}/Valores?$filter=SERNOME eq 'RDPC' and TERCODIGO eq '{uf_id}'"
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
            dados = response.json()
            if "value" in dados and len(dados["value"]) > 0:
                ultimo_dado = sorted(dados["value"], key=lambda x: x["VALDATA"], reverse=True)[0]
                return {
                    "indicador": "Renda Per Capita (R$)",
                    "valor": float(ultimo_dado["VALVALOR"]),
                    "ano_referencia": ultimo_dado["VALDATA"][:4]
                }
            return {}
        except requests.RequestException as err:
            print(f"[ERRO] Falha ao buscar renda per capita no IPEADATA: {err}")
            return {}


if __name__ == "__main__":
    print("Iniciando bateria de testes com correções...\n")
    api = DemografiaAPI()

    estado_sigla = "PE"
    estado_id = "26"

    print(f"--- DADOS GERAIS ({estado_sigla}) ---")
    print("IBGE Região:", api.obter_info_estado_ibge(estado_sigla))

    print(f"\n--- NATALIDADE E MORTALIDADE ({estado_sigla}) ---")
    nasc = api.obter_nascimentos_registro_civil(estado_id)
    obitos = api.obter_obitos_registro_civil(estado_id)
    print(f"Nascimentos (Último dado): {nasc.iloc[0]['Nascimentos_Recente'] if not nasc.empty else 'Erro'}")
    print(f"Óbitos (Último dado): {obitos.iloc[0]['Obitos_Recente'] if not obitos.empty else 'Erro'}")

    print(f"\n--- INDICADORES SOCIOECONÔMICOS ({estado_sigla}) ---")
    # Passando o ID numérico (26) em vez de "PE" para as funções do Ipea
    evida = api.obter_esperanca_vida_ipeadata(estado_id)
    renda = api.obter_renda_per_capita_ipeadata(estado_id)
    
    if evida:
        print(f"Esperança de Vida: {evida['valor']} anos (Referência: {evida['ano_referencia']})")
    if renda:
        print(f"Renda Per Capita: R$ {renda['valor']:.2f} (Referência: {renda['ano_referencia']})")