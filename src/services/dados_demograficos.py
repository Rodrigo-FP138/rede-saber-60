"""
Gera um CSV demográfico dos estados do projeto (AL, PB, PE, PI, RS e SE).

Usa IBGE e IPEADATA. O CSV sai na raiz do repositório, com separador vírgula,
decimal com ponto e a coluna id. Rode:

    python src/services/dados_demograficos.py
"""

import csv
import re
import unicodedata
from pathlib import Path

import requests


SIGLAS = ["AL", "PB", "PE", "PI", "RS", "SE"]
ID_ANO_ESPERANCA = "49042"
SAIDA = Path(__file__).resolve().parents[2] / "dados_demograficos.csv"


class DemografiaAPI:
    """Consulta população, idade, nascimentos, óbitos, esperança de vida e renda."""

    BASE_IBGE_AGREGADOS = "https://servicodados.ibge.gov.br/api/v3/agregados"
    BASE_IBGE_LOCALIDADES = "https://servicodados.ibge.gov.br/api/v1/localidades"
    BASE_IPEA = "http://www.ipeadata.gov.br/api/odata4"

    SERIES_IPEA = (
        ("ADH_ESPVIDA", "ipea_esperanca_vida"),
        ("ADH_ESPVIDA_HOM", "ipea_esperanca_vida_homens"),
        ("ADH_ESPVIDA_MUL", "ipea_esperanca_vida_mulheres"),
        ("ADH_RDPC", "ipea_renda_per_capita"),
        ("ADH_RDPC_HOM", "ipea_renda_per_capita_homens"),
        ("ADH_RDPC_MUL", "ipea_renda_per_capita_mulheres"),
    )

    def __init__(self, timeout: int = 60):
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "ProjetoAcademico/1.0 (Faculdade)",
        })

    def _get(self, url: str):
        resposta = self.session.get(url, timeout=self.timeout)
        resposta.raise_for_status()
        return resposta.json()

    def gerar_csv(self, caminho: Path = SAIDA) -> Path:
        print("Buscando estados no IBGE...")
        estados = [
            estado for estado in self._get(f"{self.BASE_IBGE_LOCALIDADES}/estados")
            if estado["sigla"] in SIGLAS
        ]
        estados.sort(key=lambda estado: _ordenar(estado["nome"]))
        localidades = "|".join(f"N3[{estado['id']}]" for estado in estados)
        ids = {str(estado["id"]) for estado in estados}

        print("Buscando população, sexo, idade e forma de declaração (Censo 2022)...")
        sexo = self._por_uf(self._agregado(
            "9514/periodos/2022/variaveis/93",
            localidades,
            "2[all]|286[113635]|287[100362]",
        ))
        idades = self._por_uf(self._agregado(
            "9514/periodos/2022/variaveis/93",
            localidades,
            "2[6794]|286[113635]|287[all]",
        ))
        declaracao = self._por_uf(self._agregado(
            "9514/periodos/2022/variaveis/93",
            localidades,
            "2[6794]|286[all]|287[100362]",
        ))

        print("Buscando nascimentos, óbitos, filhos tidos, esperança de vida e renda...")
        nascimentos = self._por_uf(self._agregado(
            "2679/periodos/2024/variaveis/217",
            localidades,
            "2[all]|232[0]|240[0]",
        ))
        obitos = self._por_uf(self._agregado(
            "2654/periodos/2024/variaveis/343",
            localidades,
            "2[all]|244[0]|257[0]|260[0]|1836[0]",
        ))
        filhos = self._por_uf(self._agregado("2605/periodos/2000/variaveis/695", localidades))
        esperanca = self._por_uf(self._agregado(
            "7362/periodos/2018/variaveis/2503|1940",
            localidades,
            f"2[6794,4,5]|1933[{ID_ANO_ESPERANCA}]",
        ))
        renda = self._por_uf(self._agregado(
            "10295/periodos/2022/variaveis/13431|13534",
            localidades,
            "2[all]",
        ))

        print("Buscando área e séries do IPEADATA (pode demorar)...")
        areas = self._areas(ids)
        ipea = {}
        for codigo, coluna in self.SERIES_IPEA:
            print(f"  {codigo}")
            ipea[coluna] = self._ipea_por_estado(codigo, ids)

        colunas_idade = []
        for linha in idades.get(str(estados[0]["id"]), []):
            faixa = linha["categorias"].get("Idade")
            if faixa and faixa != "Total":
                colunas_idade.append(f"idade_{_slug(faixa)}")

        colunas = [
            "id",
            "uf_id",
            "sigla",
            "estado",
            "regiao",
            "sigla_regiao",
            "area_km2",
            "populacao_total",
            "populacao_homens",
            "populacao_mulheres",
            "populacao_data_nascimento",
            "populacao_idade_presumida",
            *colunas_idade,
            "nascidos_vivos",
            "nascidos_vivos_homens",
            "nascidos_vivos_mulheres",
            "obitos",
            "obitos_homens",
            "obitos_mulheres",
            "obitos_sexo_ignorado",
            "filhos_tidos",
            "esperanca_vida",
            "esperanca_vida_homens",
            "esperanca_vida_mulheres",
            "mortalidade_infantil",
            "mortalidade_infantil_homens",
            "mortalidade_infantil_mulheres",
            "renda_media",
            "renda_media_homens",
            "renda_media_mulheres",
            "renda_mediana",
            "renda_mediana_homens",
            "renda_mediana_mulheres",
            "ipea_esperanca_vida",
            "ipea_esperanca_vida_homens",
            "ipea_esperanca_vida_mulheres",
            "ipea_ano_esperanca_vida",
            "ipea_renda_per_capita",
            "ipea_renda_per_capita_homens",
            "ipea_renda_per_capita_mulheres",
            "ipea_ano_renda",
        ]

        linhas = []
        for indice, estado in enumerate(estados, start=1):
            uf_id = str(estado["id"])
            linha_sexo = sexo.get(uf_id, [])
            linha_idade = idades.get(uf_id, [])
            linha_declaracao = declaracao.get(uf_id, [])
            linha_nasc = nascimentos.get(uf_id, [])
            linha_obito = obitos.get(uf_id, [])
            linha_filhos = filhos.get(uf_id, [])
            linha_vida = esperanca.get(uf_id, [])
            linha_renda = renda.get(uf_id, [])
            registro = {
                "id": indice,
                "uf_id": uf_id,
                "sigla": estado["sigla"],
                "estado": estado["nome"],
                "regiao": (estado.get("regiao") or {}).get("nome", ""),
                "sigla_regiao": (estado.get("regiao") or {}).get("sigla", ""),
                "area_km2": areas.get(uf_id, ""),
                "populacao_total": _achar(linha_sexo, "93", "Sexo", "Total"),
                "populacao_homens": _achar(linha_sexo, "93", "Sexo", "Homens"),
                "populacao_mulheres": _achar(linha_sexo, "93", "Sexo", "Mulheres"),
                "populacao_data_nascimento": _achar(
                    linha_declaracao, "93", "Forma de declaração da idade", "Data de nascimento"
                ),
                "populacao_idade_presumida": _achar(
                    linha_declaracao, "93", "Forma de declaração da idade", "Idade presumida"
                ),
                "nascidos_vivos": _achar(linha_nasc, "217", "Sexo", "Total"),
                "nascidos_vivos_homens": _achar(linha_nasc, "217", "Sexo", "Homens"),
                "nascidos_vivos_mulheres": _achar(linha_nasc, "217", "Sexo", "Mulheres"),
                "obitos": _achar(linha_obito, "343", "Sexo", "Total"),
                "obitos_homens": _achar(linha_obito, "343", "Sexo", "Homens"),
                "obitos_mulheres": _achar(linha_obito, "343", "Sexo", "Mulheres"),
                "obitos_sexo_ignorado": _achar(linha_obito, "343", "Sexo", "Ignorado"),
                "filhos_tidos": linha_filhos[0]["valor"] if linha_filhos else "",
                "esperanca_vida": _achar(linha_vida, "2503", "Sexo", "Total"),
                "esperanca_vida_homens": _achar(linha_vida, "2503", "Sexo", "Homens"),
                "esperanca_vida_mulheres": _achar(linha_vida, "2503", "Sexo", "Mulheres"),
                "mortalidade_infantil": _achar(linha_vida, "1940", "Sexo", "Total"),
                "mortalidade_infantil_homens": _achar(linha_vida, "1940", "Sexo", "Homens"),
                "mortalidade_infantil_mulheres": _achar(linha_vida, "1940", "Sexo", "Mulheres"),
                "renda_media": _achar(linha_renda, "13431", "Sexo", "Total"),
                "renda_media_homens": _achar(linha_renda, "13431", "Sexo", "Homens"),
                "renda_media_mulheres": _achar(linha_renda, "13431", "Sexo", "Mulheres"),
                "renda_mediana": _achar(linha_renda, "13534", "Sexo", "Total"),
                "renda_mediana_homens": _achar(linha_renda, "13534", "Sexo", "Homens"),
                "renda_mediana_mulheres": _achar(linha_renda, "13534", "Sexo", "Mulheres"),
                "ipea_esperanca_vida": ipea["ipea_esperanca_vida"].get(uf_id, {}).get("valor", ""),
                "ipea_esperanca_vida_homens": ipea["ipea_esperanca_vida_homens"].get(uf_id, {}).get("valor", ""),
                "ipea_esperanca_vida_mulheres": ipea["ipea_esperanca_vida_mulheres"].get(uf_id, {}).get("valor", ""),
                "ipea_ano_esperanca_vida": ipea["ipea_esperanca_vida"].get(uf_id, {}).get("ano", ""),
                "ipea_renda_per_capita": ipea["ipea_renda_per_capita"].get(uf_id, {}).get("valor", ""),
                "ipea_renda_per_capita_homens": ipea["ipea_renda_per_capita_homens"].get(uf_id, {}).get("valor", ""),
                "ipea_renda_per_capita_mulheres": ipea["ipea_renda_per_capita_mulheres"].get(uf_id, {}).get("valor", ""),
                "ipea_ano_renda": ipea["ipea_renda_per_capita"].get(uf_id, {}).get("ano", ""),
            }
            for linha in linha_idade:
                faixa = linha["categorias"].get("Idade")
                if faixa and faixa != "Total":
                    registro[f"idade_{_slug(faixa)}"] = linha["valor"]
            linhas.append(registro)

        caminho.parent.mkdir(parents=True, exist_ok=True)
        with caminho.open("w", encoding="utf-8-sig", newline="") as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=colunas, lineterminator="\r\n")
            escritor.writeheader()
            escritor.writerows(linhas)

        print(f"CSV gerado: {caminho}")
        print(f"{len(linhas)} estados, {len(colunas)} colunas")
        return caminho

    def _agregado(self, caminho: str, localidades: str, classificacao: str = ""):
        url = f"{self.BASE_IBGE_AGREGADOS}/{caminho}?localidades={localidades}"
        if classificacao:
            url += f"&classificacao={classificacao}"
        return self._get(url)

    def _por_uf(self, payload):
        mapa = {}
        for variavel in payload:
            for resultado in variavel.get("resultados") or []:
                cats = _categorias(resultado)
                for serie in resultado.get("series") or []:
                    uf_id = str(serie["localidade"]["id"])
                    pares = list((serie.get("serie") or {}).items())
                    ano, valor = pares[0] if pares else ("", "")
                    mapa.setdefault(uf_id, []).append({
                        "variavel": str(variavel["id"]),
                        "categorias": cats,
                        "ano": ano,
                        "valor": _numero(valor),
                    })
        return mapa

    def _areas(self, ids):
        filtro = requests.utils.quote("NIVNOME eq 'Estados'")
        dados = self._get(f"{self.BASE_IPEA}/Territorios?$filter={filtro}")
        areas = {}
        for territorio in dados.get("value") or []:
            codigo = str(territorio.get("TERCODIGO"))
            if territorio.get("NIVNOME") == "Estados" and codigo in ids:
                areas[codigo] = _area_km2(territorio.get("TERAREA"))
        return areas

    def _ipea_por_estado(self, serie: str, ids):
        dados = self._get(f"{self.BASE_IPEA}/ValoresSerie(SERCODIGO='{serie}')")
        por_estado = {}
        for item in dados.get("value") or []:
            codigo = str(item.get("TERCODIGO"))
            if item.get("NIVNOME") != "Estados" or codigo not in ids:
                continue
            ano = str(item.get("VALDATA", ""))[:4]
            atual = por_estado.get(codigo)
            if atual is None or ano > atual["ano"]:
                por_estado[codigo] = {"ano": ano, "valor": _numero(item.get("VALVALOR"))}
        return por_estado


def _numero(valor) -> str:
    if valor is None:
        return ""
    texto = str(valor).strip()
    if texto in ("", "...", "..", "-", "X"):
        return ""
    return texto


def _area_km2(valor) -> str:
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        return ""
    return f"{numero:.3f}".rstrip("0").rstrip(".")


def _categorias(resultado):
    mapa = {}
    for classificacao in resultado.get("classificacoes") or []:
        categoria = classificacao.get("categoria") or {}
        if not categoria:
            mapa[classificacao.get("nome")] = ""
            continue
        chave, nome = next(iter(categoria.items()))
        mapa[classificacao.get("nome")] = nome or str(chave)
    return mapa


def _achar(linhas, variavel: str, categoria_nome: str, categoria_valor: str) -> str:
    for linha in linhas:
        if linha["variavel"] == variavel and linha["categorias"].get(categoria_nome) == categoria_valor:
            return linha["valor"]
    return ""


def _slug(nome: str) -> str:
    texto = unicodedata.normalize("NFD", nome)
    texto = "".join(caractere for caractere in texto if unicodedata.category(caractere) != "Mn")
    return re.sub(r"[^a-z0-9]+", "_", texto.lower()).strip("_")


def _ordenar(nome: str) -> str:
    return _slug(nome).replace("_", "")


if __name__ == "__main__":
    DemografiaAPI().gerar_csv()
