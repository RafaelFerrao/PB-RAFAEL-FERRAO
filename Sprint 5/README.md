<h1 align="center">Sprint 5</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-CONCLUÍDO-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-S3%20BUCKET%20%7C%20AWS%20LAMBDA-blue?style=for-the-badge"/>
</p>

# **Desafio**

> Aqui detalho, através de um README, a resolução do desafio desenvolvido na sprint.

- [Desafio: Ingestão de Dados a partir de Múltiplas Fontes com AWS](Desafio/README.md)

# **Cursos**

> Aqui compartilho os **principais** conceitos e ferramentas que revisei ou aprendi durante a realização dos cursos listados na plataforma AI/R Learning.

## Formação Spark com Pyspark
Neste curso, foram abordados vários conceitos fundamentais sobre o Apache Spark e sua integração com Python através do PySpark. O curso traz uma visão geral do Spark, incluindo sua arquitetura, componentes principais e pequenos casos de uso. Além disso, o curso cobre tópicos como RDDs (Resilient Distributed Datasets), DataFrames, operações de transformação e ação, além de técnicas de otimização de desempenho. Boa parte do curso foi dedicada a exemplos práticos e exercícios para consolidar o aprendizado.

Achei um bom curso, que não ficou só na proposta de mostrar os comandos básicos do PySpark, mas também trouxe uma boa base teórica sobre Clusters, Partições, e formatos de dados.

## AWS Skill Builder - Fundamentals of Analytics on AWS
Esse curso oferecido pela AWS apresenta uma visão geral sobre Data Analytics, utilizando o cenário de uma empresa de streaming fictícia. O curso aborda conceitos como os Tipos de Analytics (Descritiva, Diagnóstica, Preditiva e Prescritiva) utilizando casos de uso com base no cenário proposto. 

Ao fim do curso, são apresentados os principais conceitos de Big Data e os seus 5 Vs (Volume, Velocidade, Variedade, Veracidade e Valor). Uma vez apresentadas essas bases teóricas, o curso avança para a apresentação dos principais serviços da AWS relacionados a Analytics, como S3, Athena, Redshift, EMR, Kinesis, QuickSight, Glue e Lake Formation, entre outros. Fazendo uma breve descrição de cada serviço e o seu papel, com prós e contras, dentro de processo de Analytics.

## AWS Skill Builder - Introduction to Amazon Athena
Curso extremamente breve e objetivo, com uma visão geral de como utilizar o Amazon Athena para consultas SQL em dados armazenados no S3. O curso é uma primeira introdução ao serviço, cobrindo o básico para utilizá-lo pela primeira vez.

## AWS Skill Builder - Serverless Analytics
Nesse curso, são abordadas algumas ferramentas "serverless" da AWS para analytics, como Amazon Cognito, AWS Lambda e Amazon SageMaker. Assim como o curso anterior, esse também é bem breve e bastante introdutório.

<br>

# **Exercícios**

> Nesta seção eu discorro acerca dos exercícios que realizei durante os cursos, apresentando as evidências e os códigos desenvolvidos.

## Apache Spark - Contador de Palavras

Neste exercício, foi utilizada a imagem `jupyter/all-spark-notebook` do Docker Hub para criar um ambiente de Jupyter Notebook com Apache Spark pré-instalado. O objetivo do exercício é usar o PySpark para contar a frequência de palavras do `readme.md` de introdução deste repositório.

### Passo 1: Setup do Container 

Para utilizar este container, especifiquei o [`Dockerfile`](Exercicios/conta_palavras/Dockerfile) da seguinte forma:

```Dockerfile
FROM jupyter/all-spark-notebook

COPY --chown=${NB_UID}:${NB_GID} . /home/${NB_USER}/work/

WORKDIR /home/${NB_USER}/work/

EXPOSE 8888
```

Esse dockerfile trabalha com o usuário padrão do container e cria uma pasta `work` dentro do diretório home do usuário.

Configurado o `Dockerfile`, realizei o build da imagem com o comando `docker build -t notebook_spark .` na pasta `Exercicios/conta_palavras`. Assim, cria-se uma imagem nomeada `notebook_spark`.

![](Evidencias/build_conta_palavras.png)
![](Evidencias/build_completo.png)
*Build executado com êxito*

### Passo 2: Baixando o arquivo `README.md` do GitHub

Ao rodar o container, `docker run -it -p 8888:8888 --name spark-job jupyter/all-spark-notebook`, criamos um container chamado `spark-job` e mapeamos a porta 8888 do container para a porta 8888 da máquina local, permitindo o acesso ao Jupyter Notebook via navegador. O próprio terminal do container exibe a URL para acessar o servidor Jupyter com spark.

Deste desse servidor, baixei o arquivo `README.md` deste repositório. Para isso, precisei pegar o caminho `raw` do arquivo no GitHub, que inclui o meu token de autenticação, já que o repositório é privado.

![](Evidencias/baixando_readme.png)
*O token de autenticação foi censurado na imagem*

É possível observar que o arquivo `README.md` foi baixado com sucesso para a pasta `work` do container, utilizando o comando `wget`.

### Passo 3: Contador de Palavras com PySpark

Agora, com o arquivo `README.md` baixado, abri um novo processo deste container, utilizando o comando `docker exec -it spark-job pyspark`. Assim, consigo abrir o container já executando o processo interativo do PySpark via terminal.

Na sequência, faço a leitura do arquivo `README.md` utilizando o método `read.text` do Spark. É possível observar que o arquivo foi lido corretamente, com o dataframe exibindo o conteúdo do arquivo.

![](Evidencias/terminal_interativo_1.png)

Após isso, é feito o código para contar a frequência de cada palavra no arquivo.

![](Evidencias/terminal_interativo_2.png)

```python
from pyspark.sql.functions import explode, split

word_counts = df.select(explode(split(df.value, " ")).alias("word")).groupBy("word").count()
```

Explicando o código:
- `split(df.value, " ")`: Divide o conteúdo de cada linha do dataframe em palavras, utilizando o espaço como delimitador.
- `explode(...)`: Transforma a lista de palavras resultante do `split` em várias linhas, onde cada linha contém uma única palavra.
- `alias("word")`: Renomeia a coluna resultante para "word".
- `groupBy("word").count()`: Agrupa as linhas pelo valor da coluna "word" e conta quantas vezes cada palavra aparece.

Finalmente, o resultado é exibido utilizando o método `show()`, que apresenta a contagem de palavras no arquivo `README.md`. Vale notar que não houve nenhuma filtragem ou limpeza dos dados, então o resultados parece um pouco bagunçado. Mas o objetivo do exercício foi cumprido.

## TMBD

Neste exercício, devemos criar uma conta no TMDB (The Movie Database) e utilizar a API pública para buscar informações sobre filmes. O objetivo é fazer uma requisição para obter detalhes sobre filmes.

### Passo 1: Criando a Conta e Obtendo a API Key
Não há muito o que explicar aqui, apenas crier a conta no site, e através do painel de usuário, salvar a chave de API gerada.

### Passo 2: Fazendo a Requisição
Para essa etapa, utilizei um jupyter notebook local, com um código simples em Python para fazer a requisição à API do TMDB. A chave da API foi armazenada em um arquivo `.env`, para manter a segurança.

```python
import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv() 
api_key = os.getenv("API_KEY") 

url = f"https://api.themoviedb.org/3/movie/top_rated?api_key={api_key}&amp"

response = requests.get(url)

data = response.json()

movies = []

for movie in data['results']:
    df = {
        "Titulo": movie['title'],
        "Data de lançamento": movie['release_date'],
        'Visão geral': movie['overview'],
        'Votos': movie['vote_count'],
        'Média de votos': movie['vote_average']
    }
    movies.append(df)

df = pd.DataFrame(movies)
display(df)
```

Explicando o código:
- `load_dotenv()`: Carrega as variáveis de ambiente do arquivo .env.
- `api_key = os.getenv("API_KEY")`: Obtém o valor da variável de ambiente
  API_KEY, que contém a minha chave da API do TMDB.
- `url = f"https://api.themoviedb.org/3/movie/top_rated?api_key={api_key}&amp"`: Define a URL da API do TMDB para obter os filmes mais bem avaliados, incluindo a chave da API na URL.
- `response = requests.get(url)`: Faz uma requisição GET para a URL da API e armazena a resposta na variável response.
- `data = response.json()`: Converte a resposta da API para o formato JSON e armazena na variável data.
- `movies = []`: Inicializa uma lista vazia chamada movies para armazenar os dados dos filmes.
- `for movie in data['results']:`: Itera sobre cada filme na lista de resultados retornada pela API.
- Dentro do loop, cria um dicionário df com os detalhes do filme, incluindo título, data de lançamento, visão geral, número de votos e média de votos.
- `movies.append(df)`: Adiciona o dicionário df à lista movies.

![](Evidencias/exercicio_tmdb.png)
*Resultado da requisição exibido em um DataFrame do Pandas*

# **Certificados**

![](Certificados/certificado_spark.jpg)

![](Certificados/certificado_fundamentals_of_analytics.png)

![](Certificados/certificado_serverless_analytics.png)

![](Certificados/certificado_athena.png)

<p align="center"> <sub>Feito por Rafael Ferrão</sub> </p>