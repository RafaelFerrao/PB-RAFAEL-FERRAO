# **Desafio - Modelagem de Dados - Camada Refined**

<p align="center">
  <img src="https://img.shields.io/badge/Status-Concluído-brightgreen">
  <img src="https://img.shields.io/badge/Tecnologia-AWS%20S3%20%7C%20AWS%20GLUE-blue">
  <img src="https://img.shields.io/badge/Gênero dos Filmes-Terror-yellow">
</p>

> Este README documenta o processo de resolução do desafio.

# Índice

- [Descrição do Desafio](#descrição-do-desafio)
- [Ferramentas e Tecnologias](#ferramentas-e-tecnologias-utilizadas)
- [Resolução](#resolução)


# Descrição do Desafio

Este desafio marca o encerramento e a entrega do projeto desenvolvido ao longo das últimas sprints. Nessa etapa, chegamos ao destino de tudo isso - a nossa análise de filmes e séries.

Nesta etapa, irei recapitular brevemente tudo que foi feito ao longo do desenvolvimento deste projeto e, por fim, detalhar como foi realizada a análise.


# Ferramentas e Tecnologias Utilizadas

- **Ferramentas:** Amazon Quicksight

# Resolução

## Recapitulando

### Sprint 5 - Ingestão dos Dados

#### Definição da Análise

Na sprint 4, defini qual seria o "norte" de minha análise: **Filmes de Terror da A24**. A A24 é uma produtora de filmes, relativamente jovem, e que tem desde seu início seu carro-chefe sendo filmes de terror, apostando em terror e suspense psicológico.

Para fazer essa análise, defini que queria extrair algumas informações interessantes do TMDB, como métricas de *box-office*, mas não somente isso, queria trazer dados sobre o elenco e equipe técnica por trás dos filmes de terror da A24.

#### 1. Ingestão Local (Docker + Polars)

* **Fonte:** Dois arquivos locais: `movies.csv` e `series.csv`.
* **Orquestração:** **Docker Compose** é usado para gerenciar dois serviços:
    * `bucket_setup`: Um contêiner Python/Boto3 que cria o bucket S3 e a estrutura de pastas.
    * `local_ingestion`: Um contêiner que utiliza **Polars** para ler o CSV, filtrar apenas filmes do gênero "Horror" e carregar o resultado para o S3.
* **Destino:** Os dados são salvos em `s3://datalake-rafael-ferrao/Raw/Local/CSV/YYYY/MM/DD/`.
* **Autenticação:** Realizada via montagem do volume `~/.aws` do host para que o Boto3 utilize as credenciais locais.

#### 2. Ingestão Externa (Lambda + TMDB API)

* **Fonte:** API do TMDB.
* **Execução:** Uma função **AWS Lambda** (Python 3.10) orquestra a coleta.
* **Lógica:**
    1.  Busca IDs de filmes de terror (lançados entre 2009-2025, com +40 votos) usando o endpoint `/discover`.
    2.  Utiliza `ThreadPoolExecutor` para buscar (em paralelo) os detalhes completos de cada filme.
    3.  Salva os dados em **lotes (batches)** de 100 filmes por arquivo JSON.
* **Configuração Chave:** Foi criada uma **Lambda Layer** para incluir a biblioteca `requests`, que não é nativa do Lambda.
* **Destino:** Os arquivos JSON são salvos em `s3://datalake-rafael-ferrao/Raw/TMBD/JSON/YYYY/MM/DD/`.

### Sprint 6 - Processamento da Camada Trusted

#### 1. Processamento dos Dados TMDB (JSON para Parquet)

* **Serviço:** Um Job Spark no **AWS Glue** (`tmdb_raw_to_trusted`).
* **Lógica do Script:**
    * Lê os múltiplos arquivos JSON da camada Raw de forma recursiva.
    * Extrai a data de ingestão (`year`, `month`, `day`) diretamente do caminho do arquivo no S3 (usando `input_file_name()` e regex) para criar colunas de partição.
    * Realiza transformações, como achatamento de estruturas (`credits` para `cast` e `crew`) e conversão de tipos (`release_date` para data, `revenue` para long).
* **Saída:** Salva os dados na camada Trusted em formato **Parquet**, **particionados** por ano, mês e dia.

#### 2. Processamento dos Dados Locais (CSV para Parquet)

* **Serviço:** Um segundo Job Spark no **AWS Glue**.
* **Lógica do Script:**
    * Define um **Schema (StructType)** explícito para o arquivo CSV de entrada.
    * Lê o arquivo CSV da camada Raw aplicando o schema definido.
* **Saída:** Salva os dados na camada Trusted em formato **Parquet**, com os tipos de dados corretos já aplicados.

#### 3. Catalogação e Verificação

* **Database:** Foi criada a base de dados `trusted_data` no Glue Data Catalog.
* **Crawlers:** Dois **Crawlers** do AWS Glue (um para os dados Locais, um para TMDB) foram executados para analisar os novos arquivos Parquet na camada Trusted e criar as tabelas de metadados.
* **Verificação:** O sucesso da operação foi validado de duas formas:
    1.  Consultando as novas tabelas diretamente no **Amazon Athena**.
    2.  Verificando a estrutura de arquivos Parquet (e as partições) no **AWS S3**.

### Sprint 7 - Processamento da Camada Refined e Modelagem

#### Modelagem Adotada (Star Schema)

Foi implementado um modelo **Star Schema** para otimizar a performance das consultas analíticas:

* **Tabela Fato:** `fact_movies` foi criada para centralizar as métricas quantitativas (orçamento, receita, popularidade, contagem de votos, lucro).
* **Tabelas Dimensão:** Foram criadas tabelas descritivas (`dim_movie`, `dim_date`, `dim_genre`, `dim_company`, `dim_cast`, `dim_crew`).
* **Otimização (Flattening):** Para simplificar o modelo, campos aninhados como `spoken_languages` e `production_countries` foram "achatados" (flattened) e armazenados como listas de strings diretamente na `dim_movie`, evitando joins complexos.
* **Relações Muitos-para-Muitos:** Relações complexas (como filme-para-gênero ou filme-para-ator) foram tratadas usando **tabelas ponte** (ex: `bridge_movie_genre`, `bridge_cast`).

#### Implementação com AWS Glue

A transformação foi realizada por um único Job Spark no AWS Glue (`trusted_to_refined`):

* **IAM:** Foi criada uma nova *role* (`AWSGlueServiceRole-Sprint7`) com permissões específicas para S3 e para criar/gerenciar tabelas no **AWS Glue Data Catalog**.
* **Parâmetros:** O job foi parametrizado usando variáveis de ambiente (ex: `--DATABASE_NAME`, `--REFINED_S3_PATH`).
* **Leitura:** O job lê os arquivos Parquet da camada Trusted no S3.
* **Transformações (PySpark):** O script executa a lógica de modelagem:
    1.  Converte colunas de string JSON (`genres`, `cast`, `crew`) em estruturas Spark usando `from_json`.
    2.  Usa a função `explode_outer` para "abrir" os arrays (gêneros, elenco, equipe) e popular as tabelas dimensão e ponte.
    3.  Cria a `fact_movies`, `dim_date` e as demais dimensões.
* **Escrita e Catalogação:** O script utiliza o método `.saveAsTable()` do Spark. Esta ação escreve os DataFrames como arquivos **Parquet** no S3 (camada Refined) e, simultaneamente, cria ou atualiza os metadados das tabelas no **AWS Glue Data Catalog** (dentro do banco de dados `refined_data`).

## Sprint 8 - Análise e Visualização de Dados com Quicksight

Nesta sprint final, foi utilizado o **Amazon Quicksight** para criar visualizações e painéis interativos baseados nos dados modelados na camada Refined, focando nos filmes de terror da A24.

### Importação dos Dados para o Quicksight

* **Fonte de Dados:** Foi criada uma fonte de dados conectando o Quicksight ao banco de dados `refined_data` no AWS Glue Data Catalog.
* **Conjunto de Dados:** Foram criados três conjuntos de dados para diferentes perspectivas:
    1.  **Fact + Movies + Company**: Traz métricas financeiras e informações dos filmes, relacionando-os com as suas produtoras.
    2. **Cast**: Traz as informações do dataset `Fact + Movies + Company` e adiciona detalhes do elenco.
    3. **Crew**: Similar ao conjunto de dados do elenco, mas focado na equipe técnica.
* **Transformações no Quicksight:** Foram aplicadas transformações adicionais, como criação de campos calculados (is_a24_movie, profit, roi) e alguns campos renomeados para melhor clareza, enquanto outros foram ocultados para simplificar a análise.

![](../Evidencias/Desafio/1.png)
*Datasets criados e utilizados no Quicksight*

![](../Evidencias/Desafio/2.png)
*`Fact + Movies + Company`*

![](../Evidencias/Desafio/3.png)
*`Cast`*

![](../Evidencias/Desafio/4.png)
*`Crew`*


### Criando o Dashboard

Foi criado um dashboard intitulado **"A24 Movie Analysis"**, importando os três conjuntos de dados criados anteriormente. A partir daí, foram sendo criadas diversas análises e visualizações, focando em responder algumas perguntas e obter insights interessantes sobre os filmes de terror da A24.

![](../Evidencias/Desafio/5.png)

![](../Evidencias/Desafio/10.png)



Antes de falar sobre as visualizações, irei abordar rapidamente alguns filtros que foram frequentemente utilizados, além de algumas convenções que adotei nas visualizações:

* **Filtros Comuns:**
    * `a24_movie = A24`: Filtro aplicado em quase todas as visualizações que focam apenas nos filmes da A24. O campo `a24_movie` foi criado no Quicksight como um campo calculado que verifica se a `production_company` contém "A24". Se sim, retorna "A24", caso contrário, "Outros".
    * `cast_order < 5`: Filtro utilizado nas visualizações relacionadas ao elenco, para focar apenas nos 5 atores principais de cada filme. (O campo `cast_order` indica a ordem de importância do ator no elenco, sendo 0 o ator principal).
    * `cast_order = 0`: Filtro utilizado para focar apenas no ator principal de cada filme.
    * `job = Director`: Filtro utilizado nas visualizações relacionadas à equipe técnica, para focar apenas nos diretores dos filmes.
    * `job = Director OR job = Writer`: Filtro utilizado para focar em diretores e roteiristas.

    
![](../Evidencias/Desafio/6.png)
![](../Evidencias/Desafio/7.png)
![](../Evidencias/Desafio/9.png)
![](../Evidencias/Desafio/8.png)

* **Formatação de Números:**
    * Valores monetários (orçamento, receita, lucro) foram formatados para utilizar unidades (k,M,B...) automaticamente para melhor legibilidade.
    * Percentuais (ROI) foram formatados utilizando o `.` como separador da parte inteira e o símbolo de porcentagem (%), sem casas decimais.
* **Legendas**: Sempre que possível, utilizei as legendas no topo das visualizações para aproveitar melhor o espaço horizontal do dashboard, que é mais limitado (a única exceção foi no gráfico de dispersão ao final, onde a legenda foi mantida ao lado direito).

### Visualizações Criadas

1. **KPIs**: Quatro KPIs principais foram criados para fornecer uma visão geral rápida dos filmes de terror da A24:
    * Lucro Total
    * ROI Médio
    * Orçamento Médio
    * Filmes Lançados
    * Nota Média
    
    ![](../Evidencias/Desafio/11.png)


    Essas métricas fornecem uma visão rápida e poderosa do desempenho financeiro e de crítica do estúdio em análise. 
    
    Com o lucro total e ROI Médio já é possível ter uma noção que o estúdio é financeiramente saudável. 
    
    O orçamento médio fala sobre o porte dos filmes produzidos, que no geral são filmes de orçamento moderado/modesto. 
    
    O total de filmes lançados dá uma ideia do volume de produção do estúdio e também ajuda a contextualizar as demais visualizações (pois assim, sabe-se quantos filmes estão sendo analisados em um determinado gráfico)

    E por fim, a nota média traz uma perspectiva qualitativa, mostrando que os filmes do estúdio são relativamente bem avaliados pelo público.

2. **Principais Sucessos de Bilheteria**
    
    ![](../Evidencias/Desafio/12.png)
    * **Gráfico de barras horizontais** mostrando os 10 filmes de terror da A24 com maior receita de bilheteria.
    * **Barras**: receita e orçamento.
    * **Insights**: Identificação dos maiores sucessos financeiros do estúdio. Também é possível que alguns filmes tiveram uma receita significativa, e grande parte dos filmes tiveram orçamentos relativamente baixos, indicando um ótimo retorno sobre o investimento.

3. **Produção Anual, Popularidade e Avaliação**
    
    ![](../Evidencias/Desafio/13.png)
    * **Gráfico Combinado de Barras Agrupadas** mostrando a quantidade de filmes lançados por ano, popularidade média e nota média.
    * **Eixo X**: ano de lançamento.
    * **Barras**: quantidade de filmes lançados por ano.
    * **Linhas**: popularidade média e nota média.
    * **Insights**: Observação das tendências na produção anual, popularidade e avaliação dos filmes ao longo do tempo. É possível observar que o estúdio **está aumentando sua produção** (apesar dos gaps em 2015 e 2020, o segundo provavelmente se deu pela pandemia de COVID-19), **os filmes estão se tornando mais populares** e como a **qualidade percebida (nota) se mantem estável**.

4. **Impacto Crítica (Nota) vs. Impacto Comercial (ROI)**
    
    ![](../Evidencias/Desafio/14.png)
    * **Gráfico de Dispersão** mostrando a relação entre a nota média dos filmes e o ROI.
    * **Eixo Y**: Avaliação.
    * **Eixo X**: ROI.
    * **Tamanho dos Pontos**: Lucro.
    * **Insights**: Análise da correlação entre a qualidade percebida (nota) e o sucesso comercial (ROI). É possível observar que a maioria dos filmes que foram um fracasso comercial (ROI negativo) também receberam notas baixas, embora existam exceções. Os filmes mais lucrativos tendem a ter notas mais altas, sugerindo que a qualidade pode influenciar o sucesso financeiro. E, além disso tudo, é possível identificar alguns outliers interessantes, como filmes com notas médias que tiveram um ROI excepcionalmente alto.

5. **ROI vs. Orçamento**
    
    ![](../Evidencias/Desafio/15.png)
    * **Gráfico de Dispersão** mostrando a relação entre o orçamento dos filmes e o ROI.
    * **Eixo Y**: ROI.
    * **Eixo X**: Orçamento.
    * **Insights**: Análise da relação entre o investimento inicial (orçamento) e o retorno sobre esse investimento (ROI). Logo de cara, é possível observar a abrangência de orçamentos dos filmes, que vão desde produções de baixíssimo custo até produções com orçamentos mais moderados. Não há uma correlação clara entre orçamento e ROI, indicando que filmes com orçamentos maiores não necessariamente garantem um retorno maior. Mas é possível observar que o estúdio consegue obter altos retornos financeiros mesmo trabalhando com orçamentos mais modestos, o que é um indicativo de eficiência na produção. 

6. **Distribuição de Lucro por Filme**
    
    ![](../Evidencias/Desafio/16.png)
    * **Gráfico de Cascata** mostrando a contribuição individual de cada filme para o lucro total.
    * **Eixo X**: filmes.
    * **Eixo Y**: lucro.
    * **Insights**: É possível compreender como o estúdio alcançou o seu lucro total de **$295M**. Alguns filmes contribuíram significativamente para o lucro total mas, no geral, a maioria dos filmes tem uma contribuição positiva, com alguns poucos filmes que tiveram prejuízo. Os filmes de maior sucesso claramente se destacam, mas o lucro total é definitivamente resultado do desempenho coletivo de todos os filmes. 

7. **Principais Atores da A24 por Popularidade**
    
    ![](../Evidencias/Desafio/17.png)
    * **Gráfico de Barras Horizontais** mostrando os atores principais mais populares em filmes de terror da A24. Leva em conta apenas os 5 atores principais de cada filme por meio do filtro `cast_order < 5`.
    * **Barras**: popularidade.
    * **Insights**: Identificação dos atores mais populares nos filmes de terror da A24. É possível observar algumas atrizes com nome de peso no cinema internacional, como **Sophie Thatcher** (Heretic, Maxxxine, Companion), **Anya Taylor-Joy** (The Witch, Queen's Gambit, Mad Max, The Menu...), **Jenna Ortega**, que também é destaque em diversos filmes de terror (The Babysitter: Killer Queen, Scream 2022, Wednesday...). Dessa forma, é possível perceber que, dentro do nicho de terror, a A24 consegue atrair talentos reconhecidos, o que pode contribuir para a popularidade e sucesso de seus filmes. 

8. **Principais Diretores da A24 por Avaliação Média**
    
    ![](../Evidencias/Desafio/18.png)
    * **Gráfico de Barras Horizontais** mostrando os diretores ordenados de forma decrescente pela avaliação média em filmes de terror da A24.
    * **Barras**: avaliação média.
    * **Insights**: Identificação dos diretores mais bem avaliados nos filmes de terror da A24. É possível observar diretores com uma avaliação média de seus filmes bem elevada, com alguns diretores tendo notas mais baixas. A presença desses diretores renomados sugere que a A24 está investindo em talentos criativos que trazem uma abordagem única e inovadora ao gênero, o que pode ser um fator chave para o sucesso crítico dos filmes produzidos pelo estúdio. Por outro lado, os diretores com notas mais baixas podem indicar que nem todas as escolhas criativas ressoam igualmente bem com o público ou críticos.

9. **Distribuição de Gênero dos Atores Principais**
    
    ![](../Evidencias/Desafio/19.png)
    * **Gráfico de Rosca** mostrando a distribuição dos gêneros dos atores principais (apenas o ator principal, `cast_order = 0`) em filmes de terror da A24.
    * **Segmentos**: gênero (Masculino, Feminino, Não Binário).
    * **Insights**: Análise da diversidade de gênero entre os atores principais nos filmes de terror da A24. É possível observar uma representação predominância de atrizes como protagonistas ou principais nomes dos elencos nos filmes de terror da A24. Isso pode refletir uma tendência do estúdio em destacar personagens femininas ao centro de suas narrativas de terror, o que é consistente com a presença de várias atrizes de destaque em seus filmes na visualização vista anteriormente.

10. **Distribuição de Gênero de Direção e Roteiro**
    
    ![](../Evidencias/Desafio/20.png)
    * **Gráfico de Rosca** mostrando a distribuição dos gêneros dos diretores e roteiristas em filmes de terror da A24.
    * **Segmentos**: gênero (Masculino, Feminino, Não Binário).
    * **Insights**: É possível observar que, na parte da direção e roteiro, há uma predominância de homens. Isso pode indicar que, apesar do estúdio destacar personagens femininas em seus filmes, a liderança criativa por trás das câmeras ainda é majoritariamente masculina. No entanto, a presença de mulheres e pessoas não binárias, mesmo que em menor número, sugere que há algum nível de diversidade na equipe criativa da A24.

11. **A24 vs. Demais Produtoras (ROI)**
    
    ![](../Evidencias/Desafio/21.png)
    * **Area Line Chart** (não achei alguma tradução decente) comparando o ROI médio dos filmes de terror da A24 com o ROI médio dos filmes de terror de todas as outras produtoras.
    * **Eixo X**: ano de lançamento.
    * **Eixo Y**: ROI médio.
    * **Linhas**: A24 e Outros.
    * **Insights**: Análise comparativa do desempenho financeiro da A24 em relação a outras produtoras no gênero de terror. É possível observar que, nos anos que antecederam o primeiro lançamento de terror A24, houve um aumento do ROI médio das outras produtoras, o que indica um crescimento do retorno financeiro no gênero de terror. Esse insight pode ter sido justamente a visão que motivou a A24 a investir nesse nicho. Além disso, é possível ver que a A24 acompanha a tendência do ROI das demais produtoras.

12. **A24 vs. Demais Produtoras (Avaliação)**
    
    ![](../Evidencias/Desafio/22.png)
    * **Area Line Chart** comparando a avaliação média dos filmes de terror da A24 com a avaliação média dos filmes de terror de todas as outras produtoras.
    * **Eixo X**: ano de lançamento.
    * **Eixo Y**: Avaliação média.
    * **Linhas**: A24 e Outros.
    * **Insights**: Análise comparativa da qualidade percebida (nota) dos filmes de terror da A24 em relação a outras produtoras. É possível observar que, desde o início dos lançamentos de terror da A24, o estúdio consistentemente supera a avaliação média das demais produtoras. Isso sugere que a A24 tem se destacado em termos de qualidade percebida. Desta forma, podemos inferir que a A24 não apenas entrou em um mercado em crescimento, mas que rapidamente conseguiu aclamação crítica.

13. **A24 vs. Demais Produtoras (Popularidade)**
    
    ![](../Evidencias/Desafio/23.png)
    * **Area Line Chart** comparando a popularidade média dos filmes de terror da A24 com a popularidade média dos filmes de terror de todas as outras produtoras.
    * **Eixo X**: ano de lançamento.
    * **Eixo Y**: Popularidade média.
    * **Linhas**: A24 e Outros.
    * **Insights**: Análise comparativa da popularidade dos filmes de terror da A24 em relação a outras produtoras. É possível observar que, desde o início dos lançamentos de terror da A24, o estúdio tem, geralmente, uma popularidade média superior à das demais produtoras. Isso sugere que os filmes da A24 atraem um público maior ou mais engajado. Além disso, é possível observar um "boom" recente na popularidade dos filmes de terror no geral, com a A24 acompanhando essa tendência.

14. **A24 vs. Demais Produtoras (ROI vs. Orçamento)**
    
    ![](../Evidencias/Desafio/24.png)
    * **Gráfico de Dispersão** comparando o orçamento dos filmes de terror da A24 com o ROI, em comparação com os filmes de terror de todas as outras produtoras.
    * **Eixo Y**: ROI.
    * **Eixo X**: Orçamento.
    * **Color Groups**: A24 e Outros.
    * **Insights**: Análise comparativa da relação entre orçamento e ROI dos filmes de terror da A24 em relação a outras produtoras. É possível observar que a A24 está na parcela de produtoras que trabalham com orçamentos mais modestos, no entanto, conseguem obter retornos financeiros significativos, superando muitas produtoras. Isso reforça a ideia de que a A24 é eficiente em sua produção, conseguindo maximizar o retorno sobre investimentos relativamente baixos. Pessoalmente, já assisti alguns filmes da A24 e percebi que eles raramente utilizam efeitos especiais e isso pode ser um dos grandes responsáveis por essa eficiência, no entanto os dados não trazem essa informação.
    * ***OBSERVAÇÃO**: Infelizmente não consegui encontrar uma forma de fazer o ponto da produtora A24 ficar sobreposto aos demais no Quicksight. Com o dashboard interativo isso não é um problema, mas para a versão estática do PDF sim. Então utilizei um label que ajuda a localizar a posição do ponto no meio dos demais.*