# Bases Tratadas para Análise de Cursos de TI na Paraíba

Repositório destinado à disponibilização das bases de dados tratadas e dos materiais utilizados em uma pesquisa sobre fatores socioeconômicos relacionados ao acesso, à permanência, à evasão e à conclusão em cursos de Tecnologia da Informação (TI) de instituições públicas de ensino superior da Paraíba.

O projeto foi desenvolvido como parte de um Trabalho de Conclusão de Curso (TCC), com o objetivo de contribuir para a compreensão das desigualdades socioeconômicas na educação superior e da trajetória acadêmica dos estudantes de cursos de TI.

## Sobre o projeto

A pesquisa investiga a relação entre fatores socioeconômicos e diferentes etapas da trajetória acadêmica em cursos de TI, considerando aspectos relacionados ao ingresso, às modalidades de concorrência, à situação acadêmica dos estudantes e ao apoio social.

Para isso, foram utilizadas duas fontes principais de dados educacionais:

- **Sistema de Seleção Unificada (SiSU):** dados referentes aos processos seletivos realizados entre 2019 e 2023.
- **Censo da Educação Superior:** dados referentes aos anos de 2019 a 2024.

Os arquivos originais utilizados na pesquisa, antes da aplicação dos procedimentos de tratamento, foram obtidos em **11 de setembro de 2026**. Essa data corresponde à coleta dos arquivos nas respectivas fontes oficiais, não aos anos de referência dos dados.

As bases foram selecionadas, tratadas e organizadas para permitir análises quantitativas e exploratórias, utilizando procedimentos de tratamento de dados, modelagem dimensional e análise estatística.

## Objetivos

O projeto busca:

- Investigar características do ingresso nos cursos de TI, considerando notas, vagas, modalidades de concorrência e critérios de reserva de vagas.
- Analisar indicadores relacionados à trajetória acadêmica, incluindo ingressantes, matrículas, concluintes, desvinculações, trancamentos e transferências.
- Examinar a participação de estudantes vinculados a critérios de reserva de vagas e renda familiar.
- Investigar a relação entre os registros de apoio social e os indicadores de trajetória acadêmica.
- Disponibilizar bases organizadas e documentadas que possam auxiliar pesquisas futuras sobre educação superior e desigualdades socioeconômicas.

## Fontes de dados

### 1. Sistema de Seleção Unificada (SiSU) — 2019 a 2023

Os dados foram obtidos no portal de Dados Abertos do Ministério da Educação (MEC).

Fonte oficial: [SiSU — Dados Abertos do MEC](https://dadosabertos.mec.gov.br/sisu)

**O conjunto utilizado contempla exclusivamente os registros da chamada regular do SiSU**, não abrangendo outras etapas de convocação, como listas de espera e chamadas posteriores.

Foram selecionadas informações relacionadas aos processos seletivos, contemplando variáveis como:

- Ano e edição do processo seletivo;
- Instituição de ensino e campus;
- Curso e modalidade de concorrência;
- Tipo de reserva de vagas;
- Quantidade de vagas ofertadas;
- Nota do candidato e nota de corte;
- Classificação e situação de aprovação;
- Situação de matrícula.

A seleção dos cursos de TI foi realizada manualmente, considerando suas denominações nos arquivos de origem.

Entre os cursos considerados estão Análise e Desenvolvimento de Sistemas, Ciência da Computação, Ciência de Dados e Inteligência Artificial, Computação, Engenharia de Computação, Redes de Computadores, Sistemas de Informação, Sistemas de Telecomunicações e Sistemas para Internet.

### 2. Censo da Educação Superior — 2019 a 2024

Os dados foram obtidos por meio dos microdados disponibilizados pelo Instituto Nacional de Estudos e Pesquisas Educacionais Anísio Teixeira (INEP).

Fonte oficial: [Microdados do Censo da Educação Superior — INEP](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-da-educacao-superior)

Foram selecionadas informações referentes aos cursos e às instituições de ensino superior, contemplando indicadores como:

- Quantidade de ingressantes;
- Quantidade de matrículas;
- Quantidade de concluintes;
- Ingressos, matrículas e conclusões por processo seletivo;
- Indicadores relacionados à reserva de vagas por renda familiar;
- Quantidade de estudantes desvinculados;
- Quantidade de estudantes com matrícula trancada;
- Quantidade de estudantes transferidos;
- Indicadores relacionados ao apoio social.

Para a identificação dos cursos da área de Tecnologia da Informação e Comunicação (TIC), foi utilizado o campo `CO_CINE_AREA_GERAL`, considerando o código 06.

## Dicionários de dados e padronização das variáveis

Para auxiliar na interpretação das variáveis utilizadas na pesquisa, são disponibilizados os seguintes materiais:

- **SiSU:** [Dicionário de Dados do SiSU — MEC](https://dadosabertos.mec.gov.br/sisu/item/133-dicionario-de-dados), documentação oficial das variáveis e seus respectivos significados.
- **Censo da Educação Superior:** dicionário de dados disponibilizado neste repositório, contendo as descrições das variáveis utilizadas na pesquisa.

### Padronização dos nomes das variáveis do SiSU

Durante o tratamento da base do SiSU, foi identificada uma divergência na nomenclatura de determinadas colunas entre os arquivos referentes aos diferentes anos e edições do processo seletivo. Para garantir a uniformidade da estrutura dos dados e permitir sua consolidação e posterior análise, foi realizada a padronização dos nomes das variáveis.

A tabela a seguir apresenta a correspondência entre os nomes utilizados nas bases tratadas e suas respectivas nomenclaturas originais:

| Nome padronizado | Nome original |
|---|---|
| `ANO` | `NU_ANO` |
| `EDICAO` | `NU_EDICAO` |
| `UF_IES` | `SG_UF_IES` |
| `SIGLA_IES` | — |
| `NOME_CAMPUS` | `NO_CAMPUS` |
| `CODIGO_CURSO` | `CO_IES_CURSO` |
| `NOME_CURSO` | `NO_CURSO` |
| `TP_COTA` | — |
| `TIPO_MOD_CONCORRENCIA` | `TP_MOD_CONCORRENCIA` |
| `MOD_CONCORRENCIA` | `DS_MOD_CONCORRENCIA` |
| `QT_VAGAS_CONCORRENCIA` | — |
| `APROVADO` | `ST_APROVADO` |
| `CLASSIFICACAO` | `NU_CLASSIFICACAO` |
| `NOTA_CORTE` | `NU_NOTACORTE` |
| `MATRICULA` | `ST_MATRICULA` |
| `NOTA_CANDIDATO` | `NU_NOTA_CANDIDATO` |

Os nomes padronizados apresentados na tabela são os utilizados nos arquivos disponibilizados neste repositório. O símbolo `—` indica que a nomenclatura original não foi alterada.

## Abrangência da pesquisa

A análise considera instituições públicas de ensino superior localizadas no estado da Paraíba.

A seleção dos cursos foi realizada de acordo com as informações disponíveis em cada base, respeitando as particularidades de classificação e organização dos dados do SiSU e do Censo da Educação Superior.

## Tratamento e preparação dos dados

O tratamento foi desenvolvido utilizando a linguagem Python, com a biblioteca Pandas para leitura, manipulação, filtragem e organização dos arquivos CSV.

As principais etapas realizadas foram:

1. **Leitura dos arquivos:** identificação dos arquivos, codificações e separadores utilizados nas bases originais.
2. **Padronização:** uniformização de nomes de colunas, formatos e estruturas dos arquivos.
3. **Seleção de variáveis:** manutenção apenas das colunas necessárias para as análises propostas.
4. **Filtragem dos registros:** seleção das instituições, cursos, períodos e informações pertinentes ao escopo da pesquisa.
5. **Verificação da consistência:** inspeção de colunas, valores distintos, campos vazios e diferenças estruturais entre os arquivos.
6. **Organização dos dados:** preparação das bases para a modelagem dimensional e posterior utilização no Power BI.

Para lidar com arquivos de maior dimensão e reduzir o consumo de memória, foram utilizadas leituras em blocos (*chunks*), com processamento de até 100.000 registros por bloco.

Os arquivos tratados foram padronizados utilizando o separador `;` e a codificação UTF-8 com BOM (`utf-8-sig`), buscando preservar caracteres especiais e facilitar a importação no Power BI.

## Modelagem dimensional

Após o tratamento, os dados foram organizados em modelos dimensionais independentes para o SiSU e para o Censo da Educação Superior.

A modelagem foi estruturada utilizando tabelas fato e tabelas dimensão, com chaves substitutas (*surrogate keys*) para estabelecer os relacionamentos entre as informações.

### Modelo dimensional do SiSU

O modelo é composto pelas seguintes tabelas:

| Tabela | Descrição |
|---|---|
| `DIM_TEMPO_SISU` | Informações de ano e edição do processo seletivo. |
| `DIM_IES_SISU` | Identificação das instituições de ensino superior. |
| `DIM_CAMPUS_SISU` | Identificação dos campi vinculados às instituições. |
| `DIM_CURSO_SISU` | Informações dos cursos ofertados. |
| `DIM_CONCORRENCIA_SISU` | Modalidades de concorrência e tipos de reserva de vagas. |
| `FATO_SISU` | Registros e indicadores relacionados aos processos seletivos. |

### Modelo dimensional do Censo da Educação Superior

O modelo é composto pelas seguintes tabelas:

| Tabela | Descrição |
|---|---|
| `DIM_TEMPO_CENSO` | Ano de referência do Censo. |
| `DIM_IES_CENSO` | Identificação das instituições e tipo de rede. |
| `DIM_LOCALIZACAO_CENSO` | Identificação da unidade federativa. |
| `DIM_CURSO_CENSO` | Informações e classificações dos cursos. |
| `FATO_CENSO` | Indicadores de ingresso, matrícula, conclusão, situação acadêmica e apoio social. |

Os modelos foram organizados para utilização no Power BI, mantendo relacionamentos entre as tabelas dimensão e suas respectivas tabelas fato.

## Organização do repositório

Os arquivos estão organizados conforme sua finalidade:

```text
.
├── README.md
├── scripts/
│   └── Scripts Python utilizados no tratamento
│
├── dicionarios/
│   ├── Dicionário de dados do SiSU
│   └── Dicionário de dados do Censo
│
└── dados_tratados/
    ├── sisu/
    │   └── Bases tratadas e tabelas dimensionais
    │
    └── censo/
        └── Bases tratadas e tabelas dimensionais
```

A organização acima apresenta a estrutura geral do projeto. Os arquivos e diretórios específicos podem variar conforme a versão disponibilizada.

## Considerações metodológicas e limitações

As bases utilizadas possuem estruturas, períodos de referência e unidades de observação diferentes. Por esse motivo, os indicadores do SiSU e do Censo da Educação Superior são analisados considerando suas respectivas características.

Os dados do SiSU representam informações relacionadas aos processos seletivos e não permitem, isoladamente, acompanhar toda a trajetória acadêmica dos candidatos após o ingresso. Além disso, os registros disponibilizados neste projeto correspondem somente à chamada regular.

Já os dados do Censo permitem observar indicadores anuais dos cursos e das instituições, mas não estabelecem, por si só, o acompanhamento individual de uma mesma coorte de estudantes ao longo dos anos.

Também é importante destacar que a variável de estudantes desvinculados não representa exclusivamente casos de evasão, pois pode abranger diferentes situações de encerramento do vínculo com o curso, incluindo transferências e desligamentos.

As análises realizadas possuem caráter quantitativo e exploratório. Portanto, associações e correlações identificadas entre variáveis não devem ser interpretadas automaticamente como relações de causalidade.

## Utilização dos dados

As bases disponibilizadas podem auxiliar estudantes e pesquisadores interessados em:

- Estudos sobre acesso e permanência na educação superior;
- Análises de evasão e conclusão em cursos de TI;
- Pesquisas sobre políticas de cotas e reserva de vagas;
- Estudos relacionados à assistência e ao apoio social;
- Aplicações de mineração de dados educacionais;
- Construção de indicadores e visualizações no Power BI.

Para interpretar corretamente as informações, recomenda-se consultar os dicionários de dados e as fontes oficiais utilizadas na pesquisa.

## Privacidade e condições de compartilhamento

A disponibilização dos arquivos deve respeitar as condições de uso das fontes originais e as normas aplicáveis à proteção de dados pessoais.

Antes da publicação, é necessário verificar se os arquivos tratados não contêm informações pessoais ou combinações de variáveis que possam permitir a identificação direta ou indireta de indivíduos.

Em especial, registros do SiSU que contenham notas, classificações, curso e informações de matrícula devem passar por uma avaliação de risco de identificação antes de serem disponibilizados publicamente. Quando necessário, deve-se priorizar a divulgação de informações agregadas.

Os dados disponibilizados neste repositório não substituem as bases e documentações oficiais do MEC e do INEP.

## Tecnologias utilizadas

- **Python:** linguagem utilizada no tratamento dos dados.
- **Pandas:** biblioteca utilizada para manipulação e organização dos arquivos.
- **CSV:** formato utilizado para armazenamento das bases tratadas.
- **Power BI:** ferramenta utilizada para modelagem, análise e visualização dos dados.

## Referência e citação

Caso utilize as bases disponibilizadas neste repositório em trabalhos acadêmicos ou pesquisas, recomenda-se citar tanto este projeto quanto as fontes oficiais dos dados.

Sugestão de referência para este repositório:

> NASCIMENTO FILHO, João Olívio do. Bases tratadas do SiSU (2019–2023) e do Censo da Educação Superior (2019–2024) para análise de cursos de TI na Paraíba. GitHub, 2026. Disponível em: [URL DO REPOSITÓRIO]. Acesso em: [DATA DE ACESSO].

## Autoria

Projeto desenvolvido como parte de um Trabalho de Conclusão de Curso do Bacharelado em Sistemas de Informação da Universidade Federal da Paraíba (UFPB).

**Autor:** João Olívio do Nascimento Filho  
**Instituição:** Universidade Federal da Paraíba (UFPB)  
**Curso:** Bacharelado em Sistemas de Informação  
**Ano:** 2026

## Licença

Até o momento, este repositório não possui uma licença de uso definida. Portanto, sua disponibilização pública não representa, por si só, autorização geral para copiar, modificar ou redistribuir os códigos, a documentação ou os demais materiais de autoria própria.

As condições de utilização dos dados provenientes de terceiros permanecem vinculadas às respectivas fontes e regras de disponibilização.
