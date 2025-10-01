<h1 align="center">Sprint 6</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-CONCLUÍDO-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-AWS%20GLUE%20-blue?style=for-the-badge"/>
</p>

# **Desafio**

> Aqui detalho, através de um README, a resolução do desafio desenvolvido na sprint.

- [Desafio: Processamento Camada Trusted com AWS Glue](Desafio/README.md)

# **Cursos**

> Aqui compartilho os **principais** conceitos e ferramentas que revisei ou aprendi durante a realização dos cursos listados na plataforma AI/R Learning.

## Fundamentals of Analytics on AWS - Part 2
Curso muito bom do Skill Builder, trazendo uma visão geral sobre Data Lakes, Data Warehouses e arquiteturas modernas de dados (Data Mesh). Este curso segue com o exemplo da empresa fictícia "AnyCompany Media" para criar alguns casos de uso teóricos. 

Como de costume, há exemplos de diversas ferramentas da AWS que podem ser empregadas para trabalhar com dados e construir Data Lakes e Data Warehouses. Porém, este curso foi além e abordou o Data Mesh, uma arquiteture de dados moderna com a qual eu ainda não havia tido contato, e achei bem interessante, com a AWS já tendo suporte à sua implementação através de suas ferramentas.

Esse curso, assim como em sua parte 1, não traz práticas e execuções das interfaces, mas aborda as ferramentas da AWS em nível teórico. Abordando o AWS Glue, Redshift, OpenSearch Service, DataZone, LakeFormation, entre outros.


## AWS Glue Getting Started
Curso muito interessante e com bastantes práticas de como utilizar o AWS Glue, permitindo interagir com os dados em um bucket S3. O curso ensina desde transformações nos dados em um processo de ETL, até mesmo fazer o *crawling* e a catalogar os dados.

O AWS Glue traz algumas ferramentas que provêm abstrações muito poderosas para configurar um pipeline *serverless*. Achei extremamente interessante e moderna a abordagem de utilizar o ETL Visual, mas também é possível trabalhar diretamente com os scripts de código que manipulam e transformam os dados. 

A utilização dos Crawlers é simples e efetiva, já fazendo a inferência do schema e catalogando os dados nas origens definidas.

## Tutoriais Técnicos - Analytics
Curso em formato de playlist no youtube que conta com bastante prática, com utilização do AWS Glue e AWS Athena. O curso acaba trazendo arquiteturas de exemplo que lembram bastante a arquitetura adotada pelo projeto que engloba as últimas sprints do PB.

Por fim, o tutorial também traz o QuickSight, que será a ferramenta central no final do projeto desenvolvido, na etapa das análises.


<br>

# **Exercícios**

> Nesta seção eu discorro acerca dos exercícios que realizei durante os cursos, apresentando as evidências e os códigos desenvolvidos.

## Parte 1 - Geração de Dados

Esse exercício trata da criação de um conjunto de dados para utilização posterior com o Spark.

Inicialmente, são pedidos alguns códigos para *warm-up*, ou seja, apenas praticar um pouco essa geração de dados com a biblioteca random.

### Warm-up - Gerando números aleatórios

Código simples para criar uma lista de 250 números aleatórios, sorteados na faixa de 1 a 1000.

```python3
import random

numbers = []

for i in range(250):
    numbers.append(random.randint(1, 1000))

numbers.reverse()

print(numbers)
```

### Warm-up - Lista animais

Outro scripts simples. Defino uma lista com 20 animais e na sequência

```python3
animals = [
    'Arara', 'Cachorro', 'Gato', 'Galinha', 'Vaca',
    'Porco', 'Cobra', 'Leão', 'Girafa', 'Elefante',
    'Cavalo', 'Pomba', 'Gambá', 'Lagarto', 'Macaco',
    'Crocodilo', 'Mosquito', 'Tigre', 'Aranha', 'Urso'
]

animals.sort()

for animal in animals:
    print(animal)

with open("animais.txt", "w", encoding="utf-8") as f:
    for animal in animals:
        f.write(animal + "\n")
```

### Gerando dados

Para essa etapa, criei o script [`name_generator.py`](Exercicios/name_generator.py), contendo o seguinte código:

```python3
import names

import random, time, os

random.seed(40)

unique_names = 39080
random_names = 10_000_000

name_list = []
for _ in range(unique_names):
    name_list.append(names.get_full_name())
    print(f"\rGenerating unique names: {_+1}/{unique_names}", end="")

print()

data = []
for _ in range(random_names):
    data.append(random.choice(name_list))
    if (_ + 1) % 100000 == 0:
        print(f"\rGenerating random names: {_+1}/{random_names}", end="")

del name_list

with open("dados/nomes_aleatorios.txt", "w") as f:
    for name in data:
        f.write(name + "\n")
```

Esse script utiliza a biblioteca `names` para gerar dados de nomes completos. O processo é dividido em duas etapas principais:

1. **Geração de nomes únicos**:
   São criados aproximadamente **39.080 nomes diferentes**, armazenados na lista `name_list`. Essa lista é construída chamando repetidamente o método `get_full_name()`.
    > **Importante**  
    > Não há verificação de duplicatas. Embora isso possa permitir a ocorrência de nomes repetidos, a probabilidade é baixa.  
    > Além disso, incluir tal verificação manualmente traria um custo computacional elevado, já que seria necessário percorrer e comparar a lista a cada inserção.  
    > Para os fins deste exercício, essa simplificação é aceitável.


2. **Criação do conjunto de dados final**:
   A partir da lista de nomes únicos, são sorteados aleatoriamente **10 milhões de nomes**, formando o vetor `data`. Essa etapa simula uma grande base de dados em que os nomes aparecem de forma repetida, refletindo melhor situações reais.

Por fim, todos os nomes são gravados em um arquivo de texto (`nomes_aleatorios.txt`), contendo **10.000.000 de linhas**, cada uma com um nome.

![](Evidencias/ex_1.png)
*Execução do script*

![](Evidencias/ex_2.png)
*Arquivo `nomes_aleatorios.txt` criado com sucesso*

## Parte 2 - Apache Spark

Nessa etapa, devemos utilizar o arquivo de dados gerado, junto com o Spark, para construir um dataframe e concluir algumas tarefas.

Antes de qualquer coisa, precisamos apenas definir a sessão do Spark e, assim, realizar a leitura do arquivo através dos métodos do Spark:

```python3
from pyspark.sql import SparkSession
from pyspark import SparkContext, SQLContext
from pyspark.sql import functions as F 
import random

spark = SparkSession \
    .builder \
    .master("local[*]") \
    .appName("Exercício Intro") \
    .getOrCreate()


df_nomes = spark.read.csv('dados/nomes_aleatorios.txt', schema='Nome STRING')
```

Neste código eu realizo a leitura através do método do CSV, que interpretará os dados no `.txt` como se fosse apenas uma coluna com N linhas. Defino um schema para deixar a visualização dos dados com o label correto da coluna.

![](Evidencias/ex_3.png)
*Visualização das 5 primeiras entradas do Dataframe*

Com os dados lidos, agora criamos e preenchemos outras duas colunas de dados: `escolaridade`, `país` e `ano de nascimento`. Para isso, definimos aleatoriamente escolaridades e países, com base em valores nas respectivas listas, e para o ano de nascimento sorteamos um ano entre 1945 e 2010.

![](Evidencias/ex_4.png)
*Visualização das 5 primeiras entrada do Dataframe, agora com `Escolaridade`, `Pais` e `AnoNascimento`*

Por fim, utilizamos estes dados preenchidos para realizar algumas consultas com o Spark SQL.

```python3
df_select = df_nomes.select("Nome").where(F.col("AnoNascimento") >= 2001)

df_select.show(10)
```
*Seleção das pessoas que nasceram em 2001 ou em anos subsequentes*


```python3
df_nomes.createOrReplaceTempView("pessoas")
spark.sql("SELECT Nome FROM pessoas WHERE AnoNascimento >= 2001").show(10)
```
*Criando tabela "pessoas" para usar o Spark SQL, e rodando um comando SQL para teste*

```python3
df_nomes.filter(
    (F.col("AnoNascimento") >= 1980) & (F.col("AnoNascimento") <= 1994)
).count()

spark.sql("SELECT count(*) FROM pessoas WHERE AnoNascimento >= 1980 and AnoNascimento <= 1994").show()
```
*Duas versões da mesma query, uma com o `.filter` do Spark, e outra com linguagem SQL*

E, por fim, a execução da última query solicitada:

![](Evidencias/ex_5.png)

# **Laboratório AWS - AWS Glue**

Nesta atividade prática, utilizamos o console da AWS para utilizar o AWS Glue, realizando operações sobre dados e criando catálogos de dados a partir de uma base.

## Passo 1 - Criando o bucket e carregando dados.

Para as etapas dessa atividade, criei um bucket via console da AWS dedicado a essa atividade, nomeado de `sprint06-lab-glue`.

![](Evidencias/lab_glue/aws_glue_0.png)
*Acima é possível observar que o bucket está criado* 

![](Evidencias/lab_glue/aws_glue_1.png)
*Arquivo `nomes.csv` carregado no caminho `lab-glue/input/`*

## Passo 2 - Criando role com permissões para o serviço

Para utilizar o AWS Glue da forma que pretendemos, devemos inicialmente definir algumas permissões para este serviço. A melhor forma é criando uma *role* específica para esse processo, com as permissões necessárias.

![](Evidencias/lab_glue/aws_glue_2.png)
*Role criada com o nome `AWSGlueServiceRole-Lab4`*

## Passo 3 - Criando database

Para a utilização do AWS Glue criamos uma base de dados, que será utilizada pelo Glue para criar tabelas que serão utilizadas pelo serviço.

![](Evidencias/lab_glue/aws_glue_3.png)

![](Evidencias/lab_glue/aws_glue_4.png)
*Observe que o database `glue-lab` foi criado com êxito*

## Passo 4 - Configurando um job

Com os passos anteriores feitos, agora partimos para o AWS Glue de fato. Para isso, utilizamos um script de Spark no executor de scripts do Glue. 

```python3
import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col, upper, desc


args = getResolvedOptions(sys.argv, ['JOB_NAME', 'S3_INPUT_PATH', 'S3_TARGET_PATH'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

source_file = args['S3_INPUT_PATH']  # caminho do nomes.csv no S3
output_path = args['S3_TARGET_PATH']

# Ler o CSV
df = spark.read.option("header", True).option("inferSchema", True).csv(source_file)

# Imprimir schema
print("Schema detectado:")
df.printSchema()

# valores 'nome' para maiúsculo
df_upper = df.withColumn("nome", upper(col("nome")))

# total de linhas
print("Total de linhas no dataframe:", df_upper.count())

# conta nomes agrupados por ano e sexo, order by ano mais recente
agrupado = df_upper.groupBy("ano", "sexo").count().orderBy(col("ano").desc())
print("Contagem de nomes por ano e sexo (ano mais recente primeiro):")
agrupado.show(10)

# nome feminino mais frequente e o ano
feminino_top = (
    df_upper.filter(col("sexo") == "F")
    .groupBy("nome", "ano")
    .count()
    .orderBy(desc("count"))
    .limit(1)
)
print("Nome feminino mais frequente e ano correspondente:")
feminino_top.show()

# nome masculino mais frequente e o ano
masculino_top = (
    df_upper.filter(col("sexo") == "M")
    .groupBy("nome", "ano")
    .count()
    .orderBy(desc("count"))
    .limit(1)
)
print("Nome masculino mais frequente e ano correspondente:")
masculino_top.show()

# total de registros para cada ano, 10 primeiros anos crescentes
totais_por_ano = (
    df_upper.groupBy("ano")
    .count()
    .orderBy(col("ano").asc())
    .limit(10)
)
print("Total de registros por ano (10 primeiros anos crescentes):")
totais_por_ano.show()


(
    df_upper.write
    .mode("overwrite")
    .partitionBy("sexo", "ano")
    .json(output_path)
)

print("Dados gravados com sucesso no S3!")

job.commit()

```

Além disso, definimos algumas variáveis de ambiente, com os caminhos de origem e destino dos dados no bucket.

![](Evidencias/lab_glue/aws_glue_5.png)
*Variáveis de ambiente criadas*

## Passo 5 - Executando o job
![](Evidencias/lab_glue/aws_glue_6.png)
*Execução do script*

![](Evidencias/lab_glue/aws_glue_7.png)
*O script finalizou sua execução com sucesso*

## Passo 6 - Verificando resultado da execução

Abaixo, é possível observar que as pastas, que são particionamentos criados pelo Spark, foram criadas com sucesso e utilizando as chaves adequadas.

![](Evidencias/lab_glue/aws_glue_8.png)

![](Evidencias/lab_glue/aws_glue_9.png)

![](Evidencias/lab_glue/aws_glue_10.png)
*Log de execução do script, que contém alguns prints do dataframe*

## Passo 7 - Criando e executando Crawlers

Para explorar a natureza dos dados, e assim obter alguns metadados que podem auxiliar nos processos futuros, utilizamos os *Crawlers*, que irão fazer uma inferência do *schema* dos dados salvos no bucket.

![](Evidencias/lab_glue/aws_glue_11.png)

![](Evidencias/lab_glue/aws_glue_12.png)
*Crawler inicializando*

![](Evidencias/lab_glue/aws_glue_13.png)
*Execução bem-sucedida do Crawler*

## Passo 8 - Conferindo resultados da execução

![](Evidencias/lab_glue/aws_glue_14.png)
*Tabela criada pela execução do Crawler*

![](Evidencias/lab_glue/aws_glue_15.png)
*Schema inferido*

## Passo 9 - Query com o AWS Athena

Com o AWS Athena utilizamos a seguinte query
```SQL
SELECT * FROM "AwsDataCatalog"."glue-lab"."frequencia_registro_nomes_eua" limit 10;
```
para consultar os dados da base de dados catalogada criada pelo glue.

![](Evidencias/lab_glue/aws_glue_16.png)
*Resultado da query*

![](Evidencias/lab_glue/aws_glue_17.png)
*Saída da query salva no bucket*

# **Certificados**

![](Certificados/aws_glue_getting_started.png)

![](Certificados/fundamentals_of_analytics_on_aws_2.png)

<p align="center"> <sub>Feito por Rafael Ferrão</sub> </p>