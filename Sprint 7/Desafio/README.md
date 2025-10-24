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

Este desafio dá continuidade ao projeto desenvolvido na etapa final do PB, marcando a conclusão do pipeline de ETL. Nesta fase, realizamos o último estágio do processo, promovendo a transição dos dados da camada Trusted para a camada Refined e aplicando a modelagem voltada a consultas analíticas (OLAP).

Para isso, utilizamos novamente o AWS Glue, em conjunto com o Spark, para o tratamento e transformação dos dados, além da criação das tabelas no AWS Data Catalog.

Ao término desta etapa, obtemos a camada Refined devidamente estruturada em uma modelagem para consultas OLAP. A camada Refined apresenta as tabelas mapeadas e prontas para serem exploradas diretamente em análises e consultas por meio do Amazon QuickSight ou Amazon Athena.


# Ferramentas e Tecnologias Utilizadas

- **Linguagem de Programação:** Python.
- **Ferramentas:** Spark. 
- **Tecnologias de nuvem:** AWS Glue, AWS S3.

# Resolução

## **Modelagem OLAP**

Antes de avançar para a criação da camada **Refined**, precisamos primeiro realizar a **modelagem dos dados**, definindo uma estrutura adequada para dar suporte eficiente às **consultas analíticas (OLAP)** que iremos realizar na etapa posterior.
Após diversas sprints trabalhando com este conjunto de dados, foi possível compreender melhor suas características e identificar a melhor forma de organizar e relacionar suas informações.

### Definição do modelo adotado

Para a etapa analítica, irei utilizar os dados provenientes do **TMDB (The Movie Database)**, já que, por meio de consultas expandidas (integrando múltiplos *endpoints*), foi possível enriquecer o dataset com informações adicionais relevantes para a análise, especialmente no contexto do **(box office)** dos filmes.

A modelagem escolhida foi o **Star Schema**, centralizando as **métricas de negócio** em uma tabela fato `fact_movies` contendo dados quantitativos, como orçamento, receita, popularidade, avaliação e contagem de votos.
Em torno dela, foram criadas **tabelas dimensão** que armazenam informações descritivas e complementares sobre os filmes, permitindo consultas analíticas flexíveis e de alta performance. Através desses dados podemos obter informações básicas de filmes (título, sinopse, status, idiomas, franquias), seus elencos e equipes técnicas, produtoras, gêneros.

![](../Evidencias/star_schema.png)

![](https://kroki.io/mermaid/svg/eNrNVcGS2jAMvfMVHmb2yA_0RnfZDtPu0mF7zxgigruJRRUHJrPsv9cxTrAdG3psDmR4kqWnJ0sBehK8IF5NmH52fKuyCo8CavZhkO4RUjEDZiJnP797eM6VgZ99mKAEXkPWAqfBkGOzKYFtmrwAFaIER5ANhPCBcCdGzgc8NCUnodrQckTNhx-BeAEeI2PYYiPHmTUmqov358S8clFlXWWBCH2xjgbGq_vxHL2yL_JJtQ9itd7_Pw0nBddTtSIhi84tw112AngPCZqW_EObbCQlVAkhiCQKIXmZRa2KF6WQ40NaXp3mFOJ7rODg6m7xWnHV1AO6QdSXQzKeN6UaoUeRAyZpllwWTdja6GXrDFssS9gqgVJLEsZ0jJJX14iciLesT1QHuLlBJCzudKMASWE3DBbvxsU0JLaBNiT0bFw6G4049DeYtyGTxR1iW6wOXLZBIIvGyfVGTxevFZdJojZJPp41Rd9hEymA1ypkr6EE9c6S5q2vkGe02uXO4MWvZ3rx2PjvEk8y2yFluR4CUhXYTeOrEykmKYot8nlc5J6T3tRAY3-kvhZXQYJTqKCGEgp2lv9ZwXExSQVtkWMFf-NmtGmjSR8e2Gw2Y-vFj_njcvU6f1m8_lq9sUf9Ws-Xb51x9OU8n2cz_Lh-RL6wqf1yTKO-57Ozz7VzX870NoXVC_u6Xj59W9xkEVkpXorE2vnEgddwqF8ylte9ZP0KuJ2u93ISOgevi-FuUjNZqVzG6KawznbG7gfvLl0yeGd0g1tne_2mk79pB8UP)

### Estrutura das dimensões

A seguir estão as principais dimensões e seu papel dentro do modelo:

* **`dim_movie`** – Contém informações descritivas dos filmes, como título, idioma original, status, coleção (franquia), e listas de idiomas e países de produção.
  Essas informações em listas foram **flattened**, ou seja, transformadas de estruturas aninhadas (arrays e objetos JSON) em colunas diretas (string lists). Por exemplo, os campos `spoken_languages` e `production_countries`, originalmente armazenados como listas de objetos, foram convertidos em arrays simples de nomes dentro da própria dimensão. Essa abordagem simplifica as consultas, sem a necessidade de múltiplos *joins* para acessar dados descritivos básicos.

* **`dim_date`** – Organiza as informações de tempo a partir da data de lançamento dos filmes, permitindo análises sazonais, por ano, mês, trimestre ou dia da semana.

* **`dim_genre`** – Armazena os diferentes gêneros cinematográficos (ex.: Drama, Ação, Comédia), associados aos filmes por meio da tabela de ligação `bridge_movie_genre`. PS: Todos os filmes tem o gênero de terror, mas há filmes com múltiplos gêneros.

* **`dim_company`** – Representa as companhias de produção envolvidas em cada filme, incluindo nome e país de origem.
  Sua relação com a fato ocorre através da tabela intermediária `bridge_movie_company`.

* **`dim_cast`** – Reúne informações sobre o elenco dos filmes, como nome, gênero, popularidade e papel desempenhado, sendo associada à fato por meio da `bridge_cast`.

* **`dim_crew`** – Contém dados sobre os membros da equipe técnica (diretores, roteiristas, produtores, etc.), com suas respectivas funções e departamentos, ligados à fato pela tabela `bridge_crew`.

### Justificativa da modelagem

A escolha do **Star Schema** se deve principalmente à sua **simplicidade estrutural** e **eficiência em consultas analíticas**.
Dessa forma, não buscou-se a normalização completa dos dados, mas sim aquelas que fossem necessárias, isso reduz a quantidade de joins para as consultas e melhora o desempenho em ferramentas de *business intelligence* (BI) e *dashboards*.
Além disso, essa modelagem é simples de ser entendida, facilitando o trabalho na etapa posterior — com o star schema, podemos rapidamente compreender a relação entre métricas (na fato) e descritores (nas dimensões).

Optou-se por **flattenar** algumas estruturas originalmente aninhadas (como listas de idiomas e países) para **diminuir a complexidade relacional** e **facilitar o consumo dos dados**. Além de que esses dados não são tão relevante para as análises (por exemplo, não iremos realizar agrupamento por idiomas e países dos filmes).

As decisões tomadas visam priorizar a **simplificidade** e a **eficiência** do modelo disponibilizado.

## **Implementação da camada Refined**

Para realizar a implementação da camada Refined, iremos mexer com diversos serviços da Amazon: S3, Glue e Data Catalog. Já que iremos mexer com esses serviços, precisamos definir algumas permissões e políticas para que o job executado pelo AWS Glue tenha as permissões necessárias.

### Criando o IAM Role

Nessa etapa, foi criada a *role* `AWSGlueServiceRole-Sprint7`, especificamente para conter as permissões necessárias para o job do AWS Glue possa executar corretamente. Essa role implementa uma política customizada criada especificamente para a tarefa de criar a camada refined.

A role criada na última sprint não pôde ser utilizada pois dessa vez optei por utilizar o Spark para criar as tabelas no Data Catalog e, para isso, são necessárias algumas permissões.

![](../Evidencias/iam_role.png)

![](../Evidencias/policy.png)
*Aqui há permissões para acesso ao S3, ferramentas do Glue e manipulação de tabelas e bd's do Data Catalog.*

### Criando a camada Refined

As modelagens que serão realizadas sobre o dataset da camada Trusted precisam ser persistidas como arquivos Parquet. Para isso, cria-se no datalake uma subpasta para a camada Refined. Desta forma, tem-se a seguinte estrutura:

![](../Evidencias/datalake.png)

Assim, na atual etapa do nosso pipeline, iremos realizar a leitura e manipulação dos dados persistidos na camada Trusted (`s3://data-lake-rafael-ferrao/Trusted/`) e salvá-los em tabelas na camada Refined (`s3://data-lake-rafael-ferrao/Refined/`).

### Criando o Job

A seguir, é criado o job `trusted_to_refined` no AWS Glue. Atribui-se a este job a role criada anteriormente, além de algumas outras configurações:

- Type: Spark
- Glue Version: 3.0
- Language: Python
- Number of workers: 2
- Job timeout: 60min

![](../Evidencias/job_config.png)

Além disso, também foram configuradas algumas variáveis de ambiente, que irão permitir que a execução do código fique mais parametrizável.

![](../Evidencias/job_env.png)

- **`--DATABASE_NAME`: refined_data**
- **`--OUTPUT_FORMAT`: parquet**
- **`--REFINED_S3_PATH`: s3://data-lake-rafael-ferrao/Refined/**
- **`--TRUSTED_S3_PATH`: s3://data-lake-rafael-ferrao/Trusted/TMDB/PARQUET/**

## **Script e Explicação**

O script a seguir está disponível em [`trusted_to_refined.py`](trusted_to_refined.py)

```python
import sys
import logging
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from pyspark.sql.types import (
    IntegerType, DateType, StringType, StructType
)

# Glue Job init
args = getResolvedOptions(sys.argv, [
    "JOB_NAME",
    "TRUSTED_S3_PATH",
    "REFINED_S3_PATH",
    "DATABASE_NAME",
    "OUTPUT_FORMAT"
])

# variaveis de ambiente
TRUSTED_S3_PATH = args["TRUSTED_S3_PATH"]
REFINED_S3_PATH = args["REFINED_S3_PATH"]
DATABASE_NAME = args["DATABASE_NAME"]
OUTPUT_FORMAT = args["OUTPUT_FORMAT"]

# setup
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# logger
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def read_trusted_data():
    logger.info(f"Lendo dados Trusted em: {TRUSTED_S3_PATH}")

    df = spark.read \
        .option("ignoreMissingFiles", "true") \
        .option("ignoreCorruptFiles", "true") \
        .parquet(TRUSTED_S3_PATH)

    df.printSchema()
    return df


def write_dataframe_s3(df_input, table_name, path_suffix, partition_keys=None, coalesce_num=None):
    """
    escreve df_input em REFINED_S3_PATH/path_suffix e cria/atualiza tabela DATABASE_NAME.table_name
    """
    if df_input.rdd.isEmpty():
        logger.warning(f"Aviso: {table_name} está vazio e não será escrito.")
        return

    output_path = f"{REFINED_S3_PATH.rstrip('/')}/{path_suffix.rstrip('/')}/"
    df_to_write = df_input

    if coalesce_num and isinstance(coalesce_num, int):
        df_to_write = df_to_write.coalesce(coalesce_num)

    # garante que o database existe
    spark.sql(f"CREATE DATABASE IF NOT EXISTS {DATABASE_NAME}")

    writer = df_to_write.write.mode("overwrite").format(OUTPUT_FORMAT).option("path", output_path)
    if partition_keys:
        writer = writer.partitionBy(*partition_keys)

    # saveAsTable cria/atualiza a tabela no Data Catalog quando executado no Glue
    writer.saveAsTable(f"{DATABASE_NAME}.{table_name}")

    logger.info(f"Escreveu {table_name} em {output_path} e registrou no Glue Data Catalog.")


def safe_from_json(df_in, colname, json_schema_str):
    """Se a coluna existir como string, converte de JSON para estrutura/array utilizando o schema string."""
    if colname in df_in.columns and isinstance(df_in.schema[colname].dataType, StringType):
        return df_in.withColumn(colname, F.from_json(F.col(colname), json_schema_str))
    return df_in


def show_table_preview(table_name, limit=5):
    """Exibe primeiras linhas da tabela no catálogo, se existir."""
    full_table_name = f"{DATABASE_NAME}.{table_name}"
    try:
        logger.info(f"Preview: {full_table_name}")
        spark.read.table(full_table_name).show(limit, truncate=False)
    except Exception as e:
        logger.warning(f"Não foi possível ler a tabela {full_table_name}. Erro: {e}")


def run_glue_etl():
    df = read_trusted_data()

    # release_date -> date + release_year
    if 'release_date' in df.columns:
        df = df.withColumn('release_date', F.to_date('release_date', 'yyyy-MM-dd'))
        df = df.withColumn('release_year', F.year('release_date').cast(IntegerType()))
    else:
        df = df.withColumn('release_date', F.lit(None).cast(DateType()))
        df = df.withColumn('release_year', F.lit(None).cast(IntegerType()))

    # tratamento de nulos em colunas numéricas
    numeric_cols = ['budget', 'revenue', 'runtime', 'vote_count', 'popularity', 'vote_average']
    for col in numeric_cols:
        if col in df.columns:
            df = df.withColumn(col, F.coalesce(F.col(col), F.lit(0)))

    # parsing JSONs (se vierem como strings)
    df = safe_from_json(df, 'genres', "array<struct<id:int,name:string>>")
    df = safe_from_json(df, 'production_companies', "array<struct<id:int,name:string,origin_country:string>>")
    df = safe_from_json(df, 'production_countries', "array<struct<iso_3166_1:string,name:string>>")
    df = safe_from_json(df, 'spoken_languages', "array<struct<iso_639_1:string,name:string>>")
    df = safe_from_json(df, 'cast', "array<struct<adult:boolean,cast_id:int,character:string,credit_id:string,gender:int,id:int,name:string,order:int,original_name:string,popularity:double,profile_path:string,known_for_department:string>>")
    df = safe_from_json(df, 'crew', "array<struct<adult:boolean,credit_id:string,known_for_department:string,gender:int,id:int,job:string,department:string,name:string,original_name:string,popularity:double,profile_path:string>>")
    df = safe_from_json(df, 'belongs_to_collection', "struct<id:int,name:string,poster_path:string,backdrop_path:string>")

    # -------- MODELAGEM --------

    # dim_date
    dim_date_df = (
        df.select('release_date')
          .where(F.col('release_date').isNotNull())
          .dropDuplicates()
          .withColumn('date_id', F.date_format('release_date', 'yyyyMMdd').cast(IntegerType()))
          .withColumn('date', F.col('release_date'))
          .withColumn('year', F.year('release_date'))
          .withColumn('month', F.month('release_date'))
          .withColumn('day', F.dayofmonth('release_date'))
          .withColumn('quarter', F.quarter('release_date'))
          .withColumn('day_of_week', F.date_format('release_date', 'EEEE'))
          .drop('release_date')
    )

    if 'release_date' in df.columns:
        date_key_df = dim_date_df.select(F.col('date').alias('release_date'), 'date_id')
        df = df.join(date_key_df, ['release_date'], 'left')
    else:
        df = df.withColumn('date_id', F.lit(None).cast(IntegerType()))

    # fact_movies
    fact_cols = ['id', 'budget', 'revenue', 'popularity', 'vote_average', 'vote_count', 'runtime', 'release_year', 'date_id']
    fact_movies_df = df.select(*[c for c in fact_cols if c in df.columns]).withColumnRenamed('id', 'movie_id')
    
    if 'budget' in fact_movies_df.columns and 'revenue' in fact_movies_df.columns:
        fact_movies_df = fact_movies_df.withColumn('profit', F.col('revenue') - F.col('budget'))

    # dim_movie (languages/countries viram arrays) (collection vira atributo)
    dim_movie_cols = ['id','title','original_title','tagline','overview','homepage','status','adult','video','original_language','release_year']
    dim_movie_existing = [c for c in dim_movie_cols if c in df.columns]
    dim_movie_select_cols = [F.col(c) for c in dim_movie_existing]
    
    if 'belongs_to_collection' in df.columns:
        dim_movie_select_cols.extend([
            F.col('belongs_to_collection.id').alias('collection_id'),
            F.col('belongs_to_collection.name').alias('collection_name')
        ])
    if 'spoken_languages' in df.columns:
        dim_movie_select_cols.append(F.col('spoken_languages.name').alias('languages'))
    if 'production_countries' in df.columns:
        dim_movie_select_cols.append(F.col('production_countries.name').alias('countries'))

    dim_movie_df = (
        df.select(*dim_movie_select_cols)
          .withColumnRenamed('id','movie_id')
          .withColumn('title', F.coalesce(F.col('title'), F.lit('N/A')))
          .withColumn('tagline', F.coalesce(F.col('tagline'), F.lit('N/A')))
          .withColumn('overview', F.coalesce(F.col('overview'), F.lit('N/A')))
          .dropDuplicates(['movie_id'])
    )

    # --- dim_genre / bridge_movie_genre ---
    if 'genres' in df.columns:
        gen_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('genres').alias('genre')) \
                   .select('movie_id', F.col('genre.id').alias('genre_id'), F.col('genre.name').alias('genre_name'))
        dim_genre_df = gen_df.where(F.col('genre_id').isNotNull()).select('genre_id','genre_name') \
                             .withColumn('genre_name', F.coalesce(F.col('genre_name'), F.lit('N/A Genre'))) \
                             .dropDuplicates(['genre_id'])
        bridge_movie_genre_df = gen_df.where(F.col('genre_id').isNotNull()).select('movie_id','genre_id').dropDuplicates()
    else:
        dim_genre_df = spark.createDataFrame([], StructType([]))
        bridge_movie_genre_df = spark.createDataFrame([], StructType([]))

    # --- dim_company / bridge_movie_company ---
    if 'production_companies' in df.columns:
        pc_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('production_companies').alias('company')) \
                  .select('movie_id', F.col('company.id').alias('company_id'), F.col('company.name').alias('company_name'), F.col('company.origin_country').alias('origin_country'))
        dim_company_df = pc_df.where(F.col('company_id').isNotNull()).select('company_id','company_name','origin_country') \
                                .withColumn('company_name', F.coalesce(F.col('company_name'), F.lit('N/A Company'))) \
                                .withColumn('origin_country', F.coalesce(F.col('origin_country'), F.lit('N/A'))) \
                                .dropDuplicates(['company_id'])
        bridge_movie_company_df = pc_df.where(F.col('company_id').isNotNull()).select('movie_id','company_id').dropDuplicates()
    else:
        dim_company_df = spark.createDataFrame([], StructType([]))
        bridge_movie_company_df = spark.createDataFrame([], StructType([]))

    # --- dim_cast / bridge_cast ---
    if 'cast' in df.columns:
        cast_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('cast').alias('c')) \
                    .select(
                        'movie_id',
                        F.col('c.id').alias('cast_id'),
                        F.col('c.character').alias('character'),
                        F.col('c.order').alias('cast_order'),
                        F.col('c.name').alias('cast_name'),
                        F.col('c.original_name').alias('original_name'),
                        F.col('c.gender').alias('gender'),
                        F.col('c.adult').alias('adult'),
                        F.col('c.popularity').alias('popularity'),
                        F.col('c.known_for_department').alias('known_for_department')
                    )
        valid_cast_df = cast_df.where(F.col('cast_id').isNotNull())
        dim_cast_df = valid_cast_df.select('cast_id','cast_name','original_name','gender','adult','popularity','known_for_department') \
                                     .dropDuplicates(['cast_id'])
        bridge_cast_df = valid_cast_df.select('movie_id','cast_id','character','cast_order')
    else:
        dim_cast_df = spark.createDataFrame([], StructType([]))
        bridge_cast_df = spark.createDataFrame([], StructType([]))

    # --- dim_crew / bridge_crew ---
    if 'crew' in df.columns:
        crew_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('crew').alias('c')) \
                    .select(
                        'movie_id',
                        F.col('c.id').alias('crew_id'),
                        F.col('c.name').alias('crew_name'),
                        F.col('c.original_name').alias('original_name'),
                        F.col('c.gender').alias('gender'),
                        F.col('c.adult').alias('adult'),
                        F.col('c.popularity').alias('popularity'),
                        F.col('c.known_for_department').alias('known_for_department'),
                        F.col('c.job').alias('job'),
                        F.col('c.department').alias('department')
                    )
        # O crew_id pode não ser nulo, mas ser 0 ou duplicado, vamos filtrar por nulo
        valid_crew_df = crew_df.where(F.col('crew_id').isNotNull())
        dim_crew_df = valid_crew_df.select('crew_id','crew_name','original_name','gender','adult','popularity','known_for_department') \
                                   .dropDuplicates(['crew_id'])
        bridge_crew_df = valid_crew_df.select('movie_id','crew_id','job','department')
    else:
        dim_crew_df = spark.createDataFrame([], StructType([]))
        bridge_crew_df = spark.createDataFrame([], StructType([]))

    # -------- Escrita das tabelas no S3 / Data Catalog --------
    # dimensões simples
    write_dataframe_s3(dim_date_df, 'dim_date', 'dim_date', coalesce_num=1)
    write_dataframe_s3(dim_movie_df, 'dim_movie', 'dim_movie', partition_keys=['release_year'])
    # fato
    write_dataframe_s3(fact_movies_df, 'fact_movies', 'fact_movies', partition_keys=['release_year'])

    # dimensões e bridges adicionais
    write_dataframe_s3(dim_genre_df, 'dim_genre', 'dim_genre', coalesce_num=1)
    write_dataframe_s3(bridge_movie_genre_df, 'bridge_movie_genre', 'bridge_movie_genre', coalesce_num=1)

    write_dataframe_s3(dim_company_df, 'dim_company', 'dim_company', coalesce_num=1)
    write_dataframe_s3(bridge_movie_company_df, 'bridge_movie_company', 'bridge_movie_company', coalesce_num=1)

    write_dataframe_s3(dim_cast_df, 'dim_cast', 'dim_cast', coalesce_num=1)
    write_dataframe_s3(bridge_cast_df, 'bridge_cast', 'bridge_cast', coalesce_num=1)

    write_dataframe_s3(dim_crew_df, 'dim_crew', 'dim_crew', coalesce_num=1)
    write_dataframe_s3(bridge_crew_df, 'bridge_crew', 'bridge_crew', coalesce_num=1)

    logger.info("ETL finalizado com sucesso")

    # -------- Previews das tabelas criadas --------
    preview_tables = [
        'dim_date', 'dim_movie', 'fact_movies',
        'dim_genre', 'bridge_movie_genre',
        'dim_company', 'bridge_movie_company',
        'dim_cast', 'bridge_cast',
        'dim_crew', 'bridge_crew'
    ]
    for t in preview_tables:
        show_table_preview(t, limit=5)

    job.commit()


if __name__ == "__main__":
    run_glue_etl()
```


### Inicialização e Configuração do Ambiente

O script começa importando as bibliotecas essenciais do AWS Glue e do PySpark:

```python
import sys
import logging
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from pyspark.sql.types import IntegerType, DateType, StringType, StructType
```

Essas bibliotecas permitem manipular **DataFrames Spark**, acessar o **Glue Data Catalog** e controlar logs, parâmetros e execução do job.

### Leitura dos Parâmetros e Inicialização do Job

O Glue injeta variáveis de ambiente via linha de comando. O script as recupera usando `getResolvedOptions`:

```python
args = getResolvedOptions(sys.argv, [
    "JOB_NAME",
    "TRUSTED_S3_PATH",
    "REFINED_S3_PATH",
    "DATABASE_NAME",
    "OUTPUT_FORMAT"
])
```

Esses parâmetros definem:

* O **nome do job**;
* O **caminho S3** de entrada (camada Trusted);
* O **caminho S3** de saída (camada Refined);
* O **nome do bd** no **AWS Glue Data Catalog**;
* O **formato de saída** (ex: Parquet).

Depois, o Spark e o Glue são inicializados:

```python
sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)
```

E o logger é configurado:

```python
logger = logging.getLogger()
logger.setLevel(logging.INFO)
```

### Leitura dos Dados Trusted

A função abaixo lê os dados da camada Trusted diretamente do S3:

```python
def read_trusted_data():
    logger.info(f"Lendo dados Trusted em: {TRUSTED_S3_PATH}")

    df = spark.read \
        .option("ignoreMissingFiles", "true") \
        .option("ignoreCorruptFiles", "true") \
        .parquet(TRUSTED_S3_PATH)

    df.printSchema()
    return df
```

Essa leitura já produz um DataFrame Spark (`df`) contendo os dados brutos dos filmes.

### Funções Utilitárias

#### Escrita dos DataFrames no S3 e no Glue Data Catalog

```python
def write_dataframe_s3(df_input, table_name, path_suffix, partition_keys=None, coalesce_num=None):
```

Essa função:

* Cria o **database** se ele não existir;
* Escreve o DataFrame em **S3** no formato configurado (ex: Parquet);
* Cria ou atualiza a **tabela no Glue Data Catalog**;
* Pode particionar os dados (ex: por `release_year`).

Exemplo:

```python
write_dataframe_s3(fact_movies_df, 'fact_movies', 'fact_movies', partition_keys=['release_year'])
```

#### Conversão de JSONs

Muitos campos (como `genres`, `cast`, `crew`) vêm como **strings JSON**.
A função `safe_from_json` converte essas colunas em arrays estruturados:

```python
def safe_from_json(df_in, colname, json_schema_str):
    if colname in df_in.columns and isinstance(df_in.schema[colname].dataType, StringType):
        return df_in.withColumn(colname, F.from_json(F.col(colname), json_schema_str))
    return df_in
```

Exemplo:

```python
df = safe_from_json(df, 'genres', "array<struct<id:int,name:string>>")
```

#### Preview das Tabelas Criadas

Após a escrita, o script mostra as primeiras linhas para validação:

```python
def show_table_preview(table_name, limit=5):
    spark.read.table(f"{DATABASE_NAME}.{table_name}").show(limit, truncate=False)
```

### Transformações e Modelagem

A função principal `run_glue_etl()` centraliza a execução.

#### Conversão de Datas e Criação de Chave de Tempo

```python
df = df.withColumn('release_date', F.to_date('release_date', 'yyyy-MM-dd'))
df = df.withColumn('release_year', F.year('release_date').cast(IntegerType()))
```

Cria também a dimensão de datas (`dim_date`), extraindo informações temporais:

```python
dim_date_df = (
    df.select('release_date')
      .where(F.col('release_date').isNotNull())
      .dropDuplicates()
      .withColumn('date_id', F.date_format('release_date', 'yyyyMMdd').cast(IntegerType()))
      .withColumn('year', F.year('release_date'))
      .withColumn('month', F.month('release_date'))
      .withColumn('day', F.dayofmonth('release_date'))
)
```

#### Tratamento de Nulos em Colunas Numéricas

Para evitar problemas em agregações:

```python
numeric_cols = ['budget', 'revenue', 'runtime', 'vote_count', 'popularity', 'vote_average']
for col in numeric_cols:
    df = df.withColumn(col, F.coalesce(F.col(col), F.lit(0)))
```

### Criação da Tabela Fato (`fact_movies`)

A tabela fato contém as métricas centrais de cada filme:

```python
fact_cols = ['id', 'budget', 'revenue', 'popularity', 'vote_average', 'vote_count', 'runtime', 'release_year', 'date_id']
fact_movies_df = df.select(*[c for c in fact_cols if c in df.columns]).withColumnRenamed('id', 'movie_id')
fact_movies_df = fact_movies_df.withColumn('profit', F.col('revenue') - F.col('budget'))
```

### Criação da Dimensão de Filmes (`dim_movie`)

Aqui ocorre o **flattening** de alguns campos compostos:

```python
dim_movie_df = (
    df.select(
        'id','title','original_title','tagline','overview','homepage',
        'status','adult','video','original_language','release_year',
        F.col('belongs_to_collection.id').alias('collection_id'),
        F.col('belongs_to_collection.name').alias('collection_name'),
        F.col('spoken_languages.name').alias('languages'),
        F.col('production_countries.name').alias('countries')
    )
    .withColumnRenamed('id','movie_id')
    .dropDuplicates(['movie_id'])
)
```

Os arrays de **idiomas** e **países de produção** são armazenados diretamente como listas, ou seja, **flattened**, em vez de criar tabelas auxiliares, como já foi abordado anteriormente.

### Criação das Demais Dimensões e Tabelas Ponte

Cada entidade multivalorada gera uma **tabela de dimensão** e uma **tabela bridge** (muitos-para-muitos):

#### Exemplo: Gêneros

```python
gen_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('genres').alias('genre'))
dim_genre_df = gen_df.select('genre.id', 'genre.name').dropDuplicates(['genre.id'])
bridge_movie_genre_df = gen_df.select('movie_id','genre.id').dropDuplicates()
```

#### Exemplo: Atores

```python
cast_df = df.select(F.col('id').alias('movie_id'), F.explode_outer('cast').alias('c'))
dim_cast_df = cast_df.select('c.id','c.name','c.popularity').dropDuplicates(['c.id'])
bridge_cast_df = cast_df.select('movie_id','c.id','c.character','c.order')
```

### Escrita das Tabelas no S3 e Registro no Glue Data Catalog

As tabelas são escritas no bucket S3 de destino, criando as dimensões e a fato:

```python
write_dataframe_s3(dim_date_df, 'dim_date', 'dim_date', coalesce_num=1)
write_dataframe_s3(dim_movie_df, 'dim_movie', 'dim_movie', partition_keys=['release_year'])
write_dataframe_s3(fact_movies_df, 'fact_movies', 'fact_movies', partition_keys=['release_year'])
```

E também as demais tabelas auxiliares:

```python
write_dataframe_s3(dim_genre_df, 'dim_genre', 'dim_genre')
write_dataframe_s3(bridge_movie_genre_df, 'bridge_movie_genre', 'bridge_movie_genre')
...
```

### Finalização

Por fim, o job exibe um preview das tabelas geradas e faz o commit:

```python
logger.info("ETL finalizado com sucesso")
for t in preview_tables:
    show_table_preview(t, limit=5)

job.commit()
```

## Resultados

### Execução do job
Com o job configurado e com o script pronto, podemos realizar a execução do job.

![](../Evidencias/job_run.png)
*É possível observar que o job executou com êxito*

### Persistindo os dados no S3
Vamos verificar se a modelagem das tabelas foi persistida na camada Refined no S3.

![](../Evidencias/s3_refined.png)
*Cada pasta contém uma tabela criada no script*

![](../Evidencias/s3_partition.png)
*É possível observar que na tabela fato há o particionamento por ano de lançamento do filme*

### Visualizando as tabelas no Data Catalog

Anteriormente criamos um banco de dados **`refined_data`** no Data Catalog, agora ele deve estar populado com as tabelas criadas pelo script spark do job.

![](../Evidencias/datacatalog_db.png)
*`refined_data` é o banco de dados criado para os dados finais do pipeline*

![](../Evidencias/datacatalog_tables.png)
*tabelas criadas na etapa de modelagem*

Vamos ver o schema da tabela fato
![](../Evidencias/datacatalog_fato.png)
*é possível ver os campos da tabela, assim como também o `release_year` usado para particionamento*

### Consultando com o Athena

Aqui foi realizada uma query bastante simples só para testar se o Athena conseguiria fazer as consultas com a modelagem criada.

```sql
SELECT * FROM "AwsDataCatalog"."refined_data"."dim_movie" limit 10;
```
#### `dim_movie`

| # | movie_id | title | tagline | overview | status | language | countries | release_year |
|:-:|:----------|:------|:---------|:-----------|:--------|:-----------|:------------|:--------------|
| 1 | 168098 | Cell | When everyone is connected... | When a strange signal pulsates through all cell phone networks... | Released | en | [United States] | 2016 |
| 2 | 100241 | I, Frankenstein | In the battle between good and evil... | 200 years after his shocking creation, Dr. Frankenstein's creature... | Released | en | [Australia, US] | 2014 |
| 3 | 245627 | Abattoir | He's been expecting you | A reporter unearths an urban legend about a home... | Released | en | [United States] | 2016 |
| 4 | 259693 | The Conjuring 2 | The next true story from the case files... | Lorraine and Ed Warren travel to north London to help a single mother... | Released | en | [United States] | 2016 |
| 5 | 138943 | Daddy's Little Girl | The Only Thing Stronger Than A Father's... | After the police find Derek’s daughter brutally murdered on the beach... | Released | en | [Australia] | 2014 |
| 6 | 146229 | Kristy | Run for your life. | When a college girl who is alone on campus over the Thanksgiving break... | Released | en | [United States] | 2014 |
| 7 | 291413 | Within | You can't keep out what is already... | A widower, his daughter, and his new wife move into a peaceful neighborhood... | Released | en | [United States] | 2016 |
| 8 | 293670 | The Wailing | Never be tempted. | A stranger arrives in a little village and soon after a mysterious sickness... | Released | ko | [South Korea] | 2016 |
| 9 | 301365 | The Neon Demon | Beauty is vicious. | When aspiring model Jesse moves to Los Angeles, her youth and vitality... | Released | en | [US, Denmark, France] | 2016 |
| 10 | 306947 | The Invitation | There is nothing to be afraid of. | Will and his new girlfriend Kira are invited to a dinner with old friends... | Released | en | [United States] | 2016 |

Na sequência, realizo outra query, mas utilizando alguns joins, para obter as métricas da fato, informações descritivas dos filmes da produtora A24, e trazendo também informações sobre o elenco.

```sql
SELECT
    *
FROM fact_movies
JOIN dim_movie
    USING(movie_id)
JOIN bridge_cast
    USING(movie_id)
JOIN dim_cast
    USING(cast_id)
WHERE homepage LIKE '%a24f%'
LIMIT 10;
```

*Essa query é um pouco estranha, mas é por conta que a produtora A24 não estava devidamente cadastrada e vinculada aos seus filmes no banco de dados do TMDB. Felizmente, todos os filmes da A24 apresentam um link para o site da produtora no campo `homepage`.*

#### `fact_movies + dim_movie + bridge e dim_cast` (alguns campos estão truncados).

| #  | cast_id | movie_id | budget  | revenue   | popularity | vote_average | vote_count | runtime | date_id  | profit   | release_year | title     | original_title | tagline                 | overview                                             | homepage                        | status   | adult | video | original_language | collection_id | collection_name        | languages | countries                                | character               | cast_order | cast_name                  | original_name               | gender | known_for_department |
|:--:|:--------|:---------|:--------|:----------|:-----------|:-------------|:-----------|:--------|:---------|:---------|:-------------|:---------|:---------------|:------------------------|:----------------------------------------------------|:--------------------------------|:---------|:-----|:------|:-----------------|:--------------|:---------------------|:----------|:-----------------------------------------|:------------------------|:-----------|:---------------------------|:---------------------------|:-------|:-------------------|
| 1  | 984834  | 310131   | 4000000 | 40423945  | 5.87       | 6.99         | 7337       | 92      | 20160219 | 36423945 | 2016         | The Witch | The Witch       | Evil takes many forms... | In 1630, a farmer relocates his family to a r... | http://a24films.com/...         | Released | false | false | en               |              |                       | [English] | [Brazil, Canada, UK, USA]                | Nobelman (uncredited)    | 32        | Jeff Smith                 | Jeff Smith                 | 2     | Acting            |
| 2  | 1806033 | 310131   | 4000000 | 40423945  | 5.87       | 6.99         | 7337       | 92      | 20160219 | 36423945 | 2016         | The Witch | The Witch       | In the battle between ... | 200 years after his shocking creation, Dr. Fra... | http://a24films.com/...         | Released | false | false | en               |              |                       | [English] | [Brazil, Canada, UK, USA]                | Chamber Pot Woman         | 31        | Heather Huntington Stewart | Heather Huntington Stewart | 0     | Acting            |
| 3  | 1806030 | 310131   | 4000000 | 40423945  | 5.87       | 6.99         | 7337       | 92      | 20160219 | 36423945 | 2016         | The Witch | The Witch       | He's been expecting you... | A reporter unearths an urban legend about a ho... | http://a24films.com/...         | Released | false | false | en               |              |                       | [English] | [Brazil, Canada, UK, USA]                | Settler                  | 30        | Corrine Manning           | Corrine Manning           | 0     | Acting            |
| 4  | 1806028 | 310131   | 4000000 | 40423945  | 5.87       | 6.99         | 7337       | 92      | 20160219 | 36423945 | 2016         | The Witch | The Witch       | The next true story...    | Lorraine and Ed Warren travel to north London ... | http://a24films.com/...         | Released | false | false | en               |              |                       | [English] | [Brazil, Canada, UK, USA]                | Settler                  | 29        | Sophie Bermudez           | Sophie Bermudez           | 0     | Acting            |
| 5  | 1806026 | 310131   | 4000000 | 40423945  | 5.87       | 6.99         | 7337       | 92      | 20160219 | 36423945 | 2016         | The Witch | The Witch       | The Only Thing Stronger... | After the police find Derek’s daughter brutall... | http://a24films.com/...         | Released | false | false | en               |              |                       | [English] | [Brazil, Canada, UK, USA]                | Settler                  | 28        | Grace Duffy               | Grace Duffy               | 0     | Acting            |


![](../Evidencias/athena_2.png)