# **Desafio - Processamento Camada Trusted com AWS Glue**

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

Este desafio dá continuidade ao projeto de análise de filmes e séries, avançando para a criação da camada Trusted dentro do Data Lake.
Nesta etapa, o objetivo é manipular e armazenar os dados ingeridos anteriormente na camada Raw, obtidos de fontes locais quanto externas, obtidas por meio da API do TMDB.

A camada Trusted será responsável por armazenar os datasets com um maior nível de tratamento, no formato Parquet, facilitando a compactação e leitura destes dados. Além disso, os dados do TMDB devem ser particionados conforme a data de ingestão, para facilitar a utilização do particionamento do Spark.

Como resultado desse processo, os dados passam a estar disponíveis na camada Trusted do Data Lake, enquanto seus metadados são catalogados automaticamente no AWS Glue Data Catalog.

Essa catalogação permite que as informações sejam consultadas diretamente no Amazon Athena, sem a necessidade de referenciar manualmente os caminhos exatos dos arquivos no S3.


# Ferramentas e Tecnologias Utilizadas

- **Linguagem de Programação:** Python.
- **Ferramentas:** Spark. 
- **Tecnologias de nuvem:** AWS Glue, AWS Athena, AWS S3.

Perfeito 👍 Aqui está a versão revisada **mantendo exatamente os caminhos das imagens originais**, mas com o mesmo refinamento de texto profissional e fluidez:

---

# Resolução

## Criação da Role no IAM

Para que os processos do AWS Glue possam interagir com outros serviços da AWS, é necessário conceder as permissões adequadas por meio do IAM.

Assim, foram atribuídas permissões semelhantes às utilizadas na tarefa do laboratório desta Sprint. Essas permissões incluem acesso de leitura e escrita ao S3, acesso ao CloudWatch (para agendamento e geração de logs) e permissões de *DataAdmin* no LakeFormation.

Vale lembrar de sempre manter o **menor privilégio**, garantindo que o processo possua apenas as permissões estritamente necessárias para a execução de suas tarefas.

Para isso, foi criada uma *role* específica no IAM destinada aos Jobs de ETL desenvolvidos nesta etapa: `AWSGlueServiceRole-Sprint6`.

![](../Evidencias/desafio/desafio%200.png)

Após a criação, essa *role* passou a ser atribuída aos jobs criados no Glue.

## Criação do Job (TMDB)

Nesta etapa, foi criado o Job responsável pelo processamento dos dados do TMDB na camada **Raw**. Inicialmente, foram definidas e configuradas as principais opções do job no AWS Glue.

O job criado foi nomeado `tmdb_raw_to_trusted`, utilizando a *role* criada anteriormente e as seguintes configurações:

* `Type = Spark` – Utilização do motor Spark para execução das tarefas.
* `Glue version = Glue 3.0` – Versão que já inclui suporte ao Python e ao Spark, atendendo aos requisitos do projeto.
* `Language = Python` – O script será desenvolvido em Python.
* `Worker type = G 1X` – Define o tipo de máquina utilizada. O tipo escolhido possui capacidade suficiente para processar o volume de dados desta etapa.
* `Requested number of workers = 2` – Limita a execução a dois workers.
* `Job timeout = 60` – Define um tempo máximo de execução de 60 minutos.

![](<../Evidencias/desafio/desafio 1.png>)
*Configuração otimizada do Glue para processar um volume reduzido de dados, resultando em menor custo de execução.*

Em seguida, foram adicionadas variáveis de ambiente para definir os caminhos de entrada e saída dos dados no S3. Os dados da camada **Raw** estão organizados em subdiretórios seguindo a hierarquia de pastas `YYYY/MM/DD`, dentro da camada `JSON`.

> Observação: foi identificado um pequeno erro de digitação no caminho do S3 durante a Sprint 5, foi utilizado **TMBD** em vez de **TMDB**. Esse detalhe será ajustado nas etapas finais do projeto, com o renomeamento dos caminhos lógicos dos arquivos da camada RAW.

```
--S3_INPUT_PATH = s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/
```

O caminho de saída também foi definido, apontando para a camada **Trusted** do datalake. Essa estrutura indica a origem dos dados (TMDB) e o formato em que serão armazenados (PARQUET):

```
--S3_OUTPUT_PATH = s3://data-lake-rafael-ferrao/Trusted/TMDB/PARQUET/
```
![](<../Evidencias/desafio/desafio 2.png>)


## Script (TMDB)

Agora, com tudo devidamente configurado, precisamos definir o script que realizará a manipulação dos dados do TMDB na camada Raw. O script utilizado está localizado em [`tmdb_job`](tmdb_job.py)

```python
import sys
import logging
from awsglue.context import GlueContext
from awsglue.utils import getResolvedOptions
from awsglue.job import Job
from pyspark.context import SparkContext
from pyspark.sql import functions as F

# Setup
args = getResolvedOptions(sys.argv, ["JOB_NAME", "S3_INPUT_PATH", "S3_OUTPUT_PATH"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# Logging padrão do Glue
logger = logging.getLogger()
logger.setLevel(logging.INFO)

input_path = args["S3_INPUT_PATH"]  
output_path = args["S3_OUTPUT_PATH"]

logger.info(f"Iniciando leitura dos arquivos JSON de {input_path}...")

# Leitura
df_raw = (
    spark.read
        .option("recursiveFileLookup", "true")
        .option("multiLine", "true")
        .option("mode", "FAILFAST")
        .json(input_path)
)

total_raw = df_raw.count()
logger.info(f"Leitura concluída. Total de registros brutos: {total_raw}")


def extract_partitions(df):
    """Extrai colunas year, month e day a partir do caminho S3 de origem."""
    print(df.withColumn("input_file", F.input_file_name()))
    
    return (
        df.withColumn("input_file", F.input_file_name())
          .withColumn("year", F.regexp_extract(F.col("input_file"), r"/(\d{4})/\d{2}/\d{2}/", 1))
          .withColumn("month", F.regexp_extract(F.col("input_file"), r"/\d{4}/(\d{2})/\d{2}/", 1))
          .withColumn("day", F.regexp_extract(F.col("input_file"), r"/\d{4}/\d{2}/(\d{2})/", 1))
          .drop("input_file")
    )

df_with_partitions = extract_partitions(df_raw)
logger.info("Data de ingestão extraída a partir dos caminhos dos arquivos.")

# Ajuste de estrutura e tipos de colunas
df_trusted = (
    df_with_partitions
        .withColumn("cast", F.col("credits.cast"))
        .withColumn("crew", F.col("credits.crew"))
        .drop("credits")
        .withColumn("release_date", F.to_date("release_date", "yyyy-MM-dd"))
        .withColumn("revenue", F.col("revenue").cast("long"))
        .withColumn("budget", F.col("budget").cast("long"))
)

logger.info("Estrutura ajustada e tipos de dados convertidos.")

df_trusted = df_trusted.repartition("year", "month", "day")

# Escrita na camada Trusted
logger.info(f"Salvando dados particionados em {output_path}...")

(
    df_trusted.write.mode("overwrite")
    .partitionBy("year", "month", "day")
    .parquet(output_path)
)

logger.info("Dados salvos com sucesso na camada Trusted.")

# Checagem
logger.info("Esquema final do DataFrame:")
df_trusted.printSchema()

logger.info("Amostra de registros:")
df_trusted.show(3, truncate=False)

job.commit()
logger.info("Job finalizado com sucesso.")
```
Abaixo, descrevo um pouco das principais partes desse código.

Nesse trecho, o spark realiza a leitura dos arquivos JSON armazenados na camada Raw. No bucket, os arquivos se encontram na estrutura de pastas por data de ingestão, como fora mencionado anteriormente.
Para realizar a leitura recursiva de todas as subpastas abaixo de `JSON/`, habilitamos o `"recursiveFileLookup`. Além disso, os jsons armazenados possuem uma estrutura de jsons aninhados e, para isso, habilitamos o `multiLine`. O `FAILFAST` permite diminuir um poucos alguns logs de warning do spark.

```python
df_raw = (
    spark.read
        .option("recursiveFileLookup", "true")
        .option("multiLine", "true")
        .option("mode", "FAILFAST")
        .json(input_path)
)
```

Nesse trecho abaixo, utilizamos o `F.input_file_name()` para obter o caminho do arquivo lido. A partir disso, extraímos a data de ingestão, utilizando regex, com `year`, `month` e `day`. Essas colunas são adicionadas ao dataset. Isso é útil para realizarmos o seu particionamento posteriormente.

```python
def extract_partitions(df):
    """Extrai colunas year, month e day a partir do caminho S3 de origem."""
    print(df.withColumn("input_file", F.input_file_name()))
    
    return (
        df.withColumn("input_file", F.input_file_name())
          .withColumn("year", F.regexp_extract(F.col("input_file"), r"/(\d{4})/\d{2}/\d{2}/", 1))
          .withColumn("month", F.regexp_extract(F.col("input_file"), r"/\d{4}/(\d{2})/\d{2}/", 1))
          .withColumn("day", F.regexp_extract(F.col("input_file"), r"/\d{4}/\d{2}/(\d{2})/", 1))
          .drop("input_file")
    )

df_with_partitions = extract_partitions(df_raw)
```

Na sequência, é criado o dataframe que será salvo na camada Trusted, contendo algumas pequenas manipulações: 

- O conjunto de dados possui a coluna `Credits`, que armazena duas listas, uma com json de informação sobre elenco e outra sobre equipe técnica. No entanto, elas ainda não estão no formato adequados de "lista de jsons". Isso é feito a partir dessa código, onde é criado uma coluna para `cast` e uma coluna para `crew`, que irão armazenar essas listas.
- O `release_date` é formatado para datetime, com o formato `"yyyy-MM--dd"`.
- As colunas `revenue` e `budget` são definidas como sendo do tipo `long`.
- O dataframe já será criado com o particionamento.

Com isso, a exportação para PARQUET preservará o schema definido, realizando a tipagem das colunas.

> Segundo orientação do monitor, o `explode` não é necessário nessa etapa, podendo ser realizada na etapa posterior. Além disso, acredito que posso adotar um caminho alternativo ao explode durante a modelagem de dados posteriormente, caso seja possível, iria diminuir bastante a redundância desses dados (principalmente quando o elenco e a equipe técnica do registro de um filme tem muitos membros).

```python
df_trusted = (
    df_with_partitions
        .withColumn("cast", F.col("credits.cast"))
        .withColumn("crew", F.col("credits.crew"))
        .drop("credits")
        .withColumn("release_date", F.to_date("release_date", "yyyy-MM-dd"))
        .withColumn("revenue", F.col("revenue").cast("long"))
        .withColumn("budget", F.col("budget").cast("long"))
)
```

A seguir, o dataframe é devidamente particionado e salvo no formato PARQUET, no caminho definido nas variáveis de ambiente.

```python
df_trusted = df_trusted.repartition("year", "month", "day")

(
    df_trusted.write.mode("overwrite")
    .partitionBy("year", "month", "day")
    .parquet(output_path)
)
```

## Execução do Job (TMDB)

Com tudo configurado, realizamos a execução do job `tmdb_raw_to_trusted`.

![](<../Evidencias/desafio/desafio 3.png>)

![](<../Evidencias/desafio/desafio 4.png>)
*Job executado com sucesso*

## Criação do Job (Local)

De maneira similar a etapa anterior, realiza-se a criação e configuração do job para o processamento do dataset Local da camada Raw.

![alt text](<../Evidencias/desafio/desafio 5.png>)

Porém, para este cenário, precisamos adaptar as variáveis de ambiente que definem os caminhos de entrada e saída do job.

O caminho abaixo referência a camada Raw, a fonte dos dados (`Local`) e o formato dos arquivos (`CSV`).

```
--S3_INPUT_PATH = s3://data-lake-rafael-ferrao/Raw/Local/CSV/
```

Já para a saída dos dados, referenciamos a camada Trusted, a fonte dos dados (`Local`) e o novo formato no qual os arquivos serão salvos (`PARQUET`).

```
--S3_OUTPUT_PATH = s3://data-lake-rafael-ferrao/Trusted/Local/PARQUET/
```


![alt text](<../Evidencias/desafio/desafio 6.png>)

## Script (Local)

Agora, definimos script para o processamento dos dados do `Local` na camada Raw. O script utilizado está localizado em [`local_job`](local_job.py).

> Vale lembrar que, neste cenário, não haverá o particionamento dos dados.

```python
import logging
import sys

from awsglue.context import GlueContext
from awsglue.job import Job
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from pyspark.sql import functions as F
from pyspark.sql.types import StructType, StructField, StringType, IntegerType, DoubleType

# Setup
args = getResolvedOptions(sys.argv, ["JOB_NAME", "S3_INPUT_PATH", "S3_OUTPUT_PATH"])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
spark.sparkContext.setLogLevel("ERROR")

job = Job(glueContext)
job.init(args["JOB_NAME"], args)

# Logging do Glue
logger = logging.getLogger()
logger.setLevel(logging.INFO)

input_path = args["S3_INPUT_PATH"]  
output_path = args["S3_OUTPUT_PATH"]

# Definindo schema
schema = StructType([
    StructField("id", StringType(), True),
    StructField("tituloPrincipal", StringType(), True),
    StructField("tituloOriginal", StringType(), True),
    StructField("anoLancamento", IntegerType(), True),
    StructField("tempoMinutos", IntegerType(), True),
    StructField("genero", StringType(), True),
    StructField("notaMedia", DoubleType(), True),
    StructField("numeroVotos", IntegerType(), True),
    StructField("generoArtista", StringType(), True),
    StructField("personagem", StringType(), True),
    StructField("nomeArtista", StringType(), True),
    StructField("anoNascimento", IntegerType(), True),
    StructField("anoFalecimento", IntegerType(), True),
    StructField("profissao", StringType(), True),
    StructField("titulosMaisConhecidos", StringType(), True),
])


logger.info(f"Iniciando leitura dos arquivos CSV de {input_path}...")

# Leitura
df_trusted = spark.read.csv(
    input_path,
    sep=",",
    schema=schema
)

total_regs = df_trusted.count()
logger.info(f"Leitura concluída. Total de registros: {total_regs}")



logger.info(f"Salvando dados em {output_path}...")

(
    df_trusted.write.mode("overwrite")
    .parquet(output_path)
)

logger.info("Dados salvos com sucesso na camada Trusted.")

# Checagem
logger.info("Esquema final do DataFrame:")
df_trusted.printSchema()

logger.info("Amostra de registros:")
df_trusted.show(3, truncate=False)

job.commit()
logger.info("Job finalizado com sucesso.")
```

Abaixo descrevo um pouco o funcionamento deste código.

Neste cenário, não havia muito o que tratar dos dados, mas podemos definir um schema que irá nos auxiliar futuramente, aproveitando do suporte que o parquet tem para armazenar os metadados do schema. 

> As colunas multivaloradas são strings separadas por vírgulas simples e, com isso, podemos definir os tipos dessas colunas como string e ainda assim realizar queries nelas com funções de string.

```python
schema = StructType([
    StructField("id", StringType(), True),
    StructField("tituloPrincipal", StringType(), True),
    StructField("tituloOriginal", StringType(), True),
    StructField("anoLancamento", IntegerType(), True),
    StructField("tempoMinutos", IntegerType(), True),
    StructField("genero", StringType(), True),
    StructField("notaMedia", DoubleType(), True),
    StructField("numeroVotos", IntegerType(), True),
    StructField("generoArtista", StringType(), True),
    StructField("personagem", StringType(), True),
    StructField("nomeArtista", StringType(), True),
    StructField("anoNascimento", IntegerType(), True),
    StructField("anoFalecimento", IntegerType(), True),
    StructField("profissao", StringType(), True),
    StructField("titulosMaisConhecidos", StringType(), True),
])
```

O trecho abaixo realiza a leitura dos dados, já utilizando o schema definido.

```python
df_trusted = spark.read.csv(
    input_path,
    sep=",",
    schema=schema
)
```

E, por fim, salvamos esse dataframe como parquet

```python
(
    df_trusted.write.mode("overwrite")
    .parquet(output_path)
)
```

## Execução do Job (Local)

![](<../Evidencias/desafio/desafio 8.png>)
*É possível observar que a execução foi bem sucedida*

## Criação dos Crawlers

Nessa etapa, são criados os Crawlers, que irão explorar as origens de dados definidas (neste caso, os arquivos .parquet) e construir um catálogo de metadados. Isso posteriormente permite que realizemos as consultas com o AWS Athena.

### Criação da base de dados

Para a catalogação e armazenamento dos dados no **Data Catalog**, foi criada uma database `trusted_data`

### LocalCrawler

O Crawler para catalogação dos dados de `Local` na camada Trusted é criado. O Schedule é definido para `on demand`, evitando execuções recorrentes, que podem acarretar em custos desnecessários.

Para as permissões, foi utilizada a *role* `AWSGlueServiceRole-Sprint6`, que fora criada anteriormente. Para o database, `trusted-data`.

![](<../Evidencias/desafio/desafio 9.png>)

![](<../Evidencias/desafio/desafio 10.png>)
*Crawler executado com êxito*

Após a execução, podemos acessar o Data Catalog para verificar a tabela criada.

![](<../Evidencias/desafio/desafio 11.png>)

![](<../Evidencias/desafio/desafio 15.png>)
*Table com o schema dos dados*

### TmdbCrawler

O Crawler para os dados do TMDB é criado exatamente da mesma forma, apenas especificando uma nova origem dos dados.

![](<../Evidencias/desafio/desafio 12.png>)

![](<../Evidencias/desafio/desafio 13.png>)
*Executado com êxito*

![](<../Evidencias/desafio/desafio 14.png>)

![](<../Evidencias/desafio/desafio 16.png>)
*Schema dos dados*

![](<../Evidencias/desafio/desafio 17.png>)
*Particionamento dos dados*

## Consultando no AWS Athena

Agora, com os dados na camada Trusted e devidamente catalogados, podemos facilmente utilizar o AWS Athena para realizar as consultas e ver se o processo de ETL de `RAW-TO-TRUSTED` foi bem sucedido.

Para isso, realizei duas simples consultas para espiar os primeiros registros dos datasets.

### Consultando Local

```SQL
SELECT * FROM "trusted_data"."parquet" limit 10;
```

![](<../Evidencias/desafio/desafio 18.png>)

### Consultando TMDB

```SQL
SELECT * FROM "trusted_data"."parquet_d78c0f2f11ee166a686c441f825ca7c2" limit 10;
```
![](<../Evidencias/desafio/desafio 19.png>)

## Camada Trusted

Agora, vamos consultar o S3 para verificar o armazenamento dos arquivos parquet na camada Trusted.

![](<../Evidencias/desafio/desafio 20.png>)

![](<../Evidencias/desafio/desafio 21.png>)

![](<../Evidencias/desafio/desafio 22.png>)
*As pastas com o sufixo `_$folder$` são criadas pelo próprio Glue*

Caminho: `s3://data-lake-rafael-ferrao/Trusted/Local/PARQUET/`
![](<../Evidencias/desafio/desafio 23.png>)

Caminho: `s3://data-lake-rafael-ferrao/Trusted/TMDB/PARQUET/year=2025/month=09/day=26/`
![](<../Evidencias/desafio/desafio 24.png>)

Assim, é possível observar que tudo foi efetuado com êxito e, portanto, **desafio concluído!**