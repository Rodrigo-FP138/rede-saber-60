# Rede Saber 60+

> **Projeto Acadêmico** desenvolvido para projetar a arquitetura de dados de um programa que conecta idosos detentores de saberes a crianças em situação de vulnerabilidade em escolas, CRAS e bibliotecas.

## Sobre o Projeto

O Brasil está envelhecendo rapidamente. O desafio deste projeto é criar a base de dados e a arquitetura para a **Rede Saber 60+**, uma iniciativa fictícia que visa mapear idosos com tempo e saberes para compartilhar, conectando-os a instituições que atendem crianças que precisam de inspiração e mentoria.

O projeto foca nos dados dos estados do Brasil

### Nossos Produtos

A solução é composta por duas frentes que consomem a mesma base de dados, mas com rigorosa separação de privacidade:

1. **Observatório (Público):** Mapa e indicadores construídos exclusivamente com dados abertos e anonimizados. Ajuda a entender onde há concentração de idosos e onde estão as crianças com maior necessidade. *Nenhum dado pessoal é exposto.*

2. **Plataforma de Encontros (Restrita):** Sistema transacional e seguro. Gerencia o cadastro de idosos, requisições de escolas, pareamento de perfis e acompanhamento dos encontros. *Contém dados pessoais e sensíveis protegidos.*

## Equipe

Projeto desenvolvido por um grupo de estudantes para a disciplina de *Arquitetura e Processamento de Dados* na Universidade *SENAI Suíço-Brasileira "Paulo Ernesto Tolle"*.

* João Pedro        - [GitHub](https://github.com/jpsantos8)

* Juan Lopes        - [GitHub](https://github.com/JuanMOLopes)

* Marcos Gomes      - [Github](https://github.com/MarcosVGomes1)

* Mohammad Salim    - [GitHub](https://github.com/moh4b-z)

* Rodrigo de Freitas - [GitHub](https://github.com/Rodrigo-FP138)

* Vitor Freitas - [GitHub](https://github.com/Vitordfz) 

## Principais Funcionalidades e Requisitos

* **Cadastro por Responsável/Procurador:** Permite que o idoso seja cadastrado por familiares, cuidadores ou profissionais do CRAS. Pais autorizam a participação das crianças. Acesso pode ser revogado a qualquer momento.

* **Omnichannel:** O sistema atende via Aplicativo e Web, consumindo a mesma API e regras de negócio.

* **Triagem de Segurança:** Validação de antecedentes criminais, horários, habilidades e distâncias.

* **Matchmaking (Pareamento):** A plataforma cruza as necessidades das escolas com o perfil dos idosos, sugerindo as melhores combinações para aprovação da coordenação.

* **Modelo Preditivo:** Algoritmo explicável (usando dados sintéticos) que estima a probabilidade de um par (idoso + turma) se manter ativo ao longo do tempo.

* **Conformidade com a LGPD:** Separação estrita entre público e privado, proteção especial para dados de saúde e infantis (ECA e LGPD arts. 11 e 14), e fluxos claros de consentimento.

## Fontes de Dados

### Dados Abertos (Observatório)

| Fonte | O que traz | Status | 
| ----- | ----- | ----- | 
| **IBGE (API SIDRA)** | Idosos por idade/município, moradias solitárias | Implementado | 
| **INSS** | Aposentadorias por município | Implementado | 
| **INEP** | Escolas, tempo integral, nota do IDEB | Implementado | 
| **MDS (CadÚnico/SUAS)** | Famílias vulneráveis e unidades do CRAS | Implementado | 
| **DATASUS (CNES)** | UBS e equipes de saúde da família | Implementado | 
| **Atlas Brasil** | IDHM por município | Implementado | 

### Dados Simulados (Plataforma Restrita)

*Integrações desenhadas via Mock e documentadas.*

* **Login gov.br:** Identidade de usuários.

* **Validação de CPF:** Prevenção de duplicidade.

* Certidão de Antecedentes
