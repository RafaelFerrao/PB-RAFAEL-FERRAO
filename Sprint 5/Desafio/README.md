# **Desafio - Ingestão de Dados a partir de Múltiplas Fontes com AWS**

<p align="center">
  <img src="https://img.shields.io/badge/Status-Concluído-brightgreen">
  <img src="https://img.shields.io/badge/Tecnologia-AWS%20S3%20%7C%20AWS%20LAMBDA-blue">
</p>

> Este README documenta o processo de resolução do desafio.

# Índice

- [Descrição do Desafio](#descrição-do-desafio)
- [Ferramentas e Tecnologias](#ferramentas-e-tecnologias-utilizadas)
- [Resolução](#resolução)


# Descrição do Desafio

O desafio proposto consiste em implementar um pipeline de ingestão de dados a partir de múltiplas fontes, utilizando serviços da AWS.

A tarefa prática foi dividida em duas etapas principais:

1. **Ingestão de Dados Locais**:

   * Criar um bucket no **Amazon S3** para armazenar os dados.
   * Fazer o upload de um arquivo CSV contendo informações de filmes, filtrando previamente os registros relevantes para a análise.
   * Organizar os arquivos no S3 seguindo uma estrutura de diretórios baseada na data da ingestão.

2. **Ingestão de Dados Externos (TMDB API) com AWS Lambda**:

   * Coletar informações de filmes de terror/mistério diretamente da **API do TMDB**.
   * Implementar a ingestão em lotes (batch ingestion), salvando os dados em formato JSON.
   * Armazenar os arquivos processados no bucket S3, também em uma estrutura de diretórios que facilita rastreabilidade e governança dos dados.
   * Utilizar **funções Lambda** para orquestrar essa etapa, garantindo execução escalável e sob demanda.

O objetivo final é construir uma base de dados consolidada em um **data lake na AWS**, que sirva de fonte para análises futuras relacionadas ao desempenho de filmes de terror, com foco nas produções da A24.

# Ferramentas e Tecnologias Utilizadas

- **Linguagem de Programação:** Python.
- **Ferramentas:** TMBD API, Boto3. 
- **Tecnologias:** Docker, AWS S3, AWS Lambda.

# Resolução

## Definição da Análise

No squad 6, o gênero atribuído ao tema do projeto foi terror/mistério. Com base nisso, defini o tema que irá nortear a análise de dados ao final do projeto: 

**"Como a produtora A24 tem se destacado na produção de filmes de terror nos últimos anos?"**

Com essa pergunta, nos propusemos a analisar o desempenho dos filmes de terror independentes da A24, que é uma produtora conhecida por lançar filmes de terror aclamados pela crítica e pelo público. A análise focará em aspectos como:

- **Métricas de Receitas e Recepção dos Filmes:** Avaliar o desempenho financeiro, percepção do público e crítica dos filmes de terror da A24 em comparação com outros filmes do mesmo gênero.

- **Histórico de Lançamentos:** Analisar a frequência e o padrão de lançamentos de filmes de terror pela A24 ao longo dos anos.

- **Queda do Gênero de Terror:** Investigar se houve uma tendência de queda na produção e recepção de filmes de terror em geral, e como a A24 cresceu e inovou nesse cenário.

- **Inovação e Diferenciação:** Examinar como a A24 se diferencia de outras produtoras de filmes de terror. Diretores experientes ou novos talentos? Elencos de peso? Altos orçamentos ou produções mais modestas?

Esses questionamentos podem sofrer leves alterações no decorrer do projeto, mas já dá uma base sólida para esse projeto. Dessa forma, isso já estabelece alguns "requisitos" sobre os dados que precisamos coletar:
- **Filmes de Terror:** Precisamos de dados que incluam informações sobre filmes classificados como terror. A análise não ocorrerá somente com filmes da A24, pois assim não teríamos um parâmetro de comparação para avaliar o desempenho da produtora.
- **Informações Financeiras:** Dados sobre receitas de bilheteria, orçamentos e outras métricas financeiras dos filmes. 
- **Elenco e Equipe:** Informações sobre atores, diretores e roteiristas envolvidos nos filmes.
- **Filmes pré-A24:** É necessário selecionar filmes de terror lançados antes da fundação da A24, que ocorreu em 2012. Isso ajudará a entender o cenário do gênero antes da entrada da produtora no mercado.

## Ingestão dos Dados Locais para o Bucket S3

Nessa etapa, o objetivo foi setar o bucket S3 e fazer o upload do `.csv` com os dados do filmes para o bucket. A execução do script de ingestão se dá localmente, com a utilização do Docker.

### Abordagem

Optei por orquestrar dois containers Docker: um para criar o bucket S3 e outro para executar o script de ingestão dos dados. 

Desta forma, temos containers isolados para cada tarefa, o que na minha visão permite uma melhor organização e facilidade para rodar cada etapa do processo de forma independente.

A estrutura deste projeto é a seguinte:
```text
.
├── bucket_setup
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── docker-compose.yml
├── local_ingestion
│   ├── data
│   │   └── raw
│   │       └── movies.csv
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
└── logs
    ├── create_bucket.log
    └── local_ingestion.log
```

Onde:

- `bucket_setup/`: Contém os scripts e Dockerfile para o serviço de criação do bucket S3.
- `local_ingestion/`: Contém os scripts e Dockerfile para o serviço de ingestão dos dados locais para o bucket S3.
- `docker-compose.yml`: Arquivo de orquestração dos containers Docker.
- `logs/`: Diretório para armazenar logs das operações.

### Criação do Bucket S3

O primeiro passo foi criar o bucket S3. Para isso, utilizei uma imagem do docker de Python, na versão 3.10, junto com a biblioteca `boto3`. Uma abordagem mais direta teria sido utilizar a imagem oficial do AWS CLI, mas optei por essa abordagem pela familiaridade com Python e `boto3`, que já havia utilizado nos desafios anteriores.

Na pasta ['bucket_setup`](/local_data_ingestion/bucket_setup/) temos a seguinte estrutura:

```text
.
├── Dockerfile
├── .env
├── main.py
└── requirements.txt
```

#### Dockerfile
```Dockerfile
FROM python:3.10-slim

WORKDIR /scripts
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
```
Dockerfile simples, utiliza a imagem do python 3.10-slim, define o diretório de trabalho como `/scripts`, copia o arquivo `requirements.txt` (que foi criado com um ambiente conda específico para esse projeto) e instala as dependências. Por fim, copia todo o conteúdo da pasta para dentro do container.

![](../Evidencias/desafio/dependencias_create_bucket.png)
*O script `create_bucket.py` foi renomeado após a print, para `main.py`*

#### Variáveis de ambiente (`.env`)
Este arquivo não contém informações sensíveis, apenas define informações necessárias para a criação do bucket. O lado positivo desta abordagem, é que é possível reutilizar o mesmo script para criar outros bucket, alterando apenas as variáveis de ambiente.

#### Script de Criação do Bucket (`main.py`)

```python
import boto3
import logging
from dotenv import load_dotenv
import os

# Configurando logger
logging.basicConfig(filename='logs/create_bucket.log', 
                    filemode='w', 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
                    level=logging.INFO)

# Lendo variáveis de ambiente
load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE")
AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")

logging.info(f"Variáveis de ambiente lidas.")


session = boto3.Session(profile_name=AWS_PROFILE)
s3 = session.client("s3")

logging.info(f"Sessão S3 iniciada.")

# Criar bucket
if AWS_REGION == "us-east-1":
    s3.create_bucket(Bucket=S3_BUCKET_NAME)
else:
    s3.create_bucket(
        Bucket=S3_BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": AWS_REGION}
    )

logging.info(f"Bucket {S3_BUCKET_NAME} criado com sucesso.")

# Cria a estrutura de pastas
folders_str = os.getenv("S3_FOLDERS")
folders = folders_str.split(",") if folders_str else []

if folders:
    for folder in folders:
        s3.put_object(Bucket=S3_BUCKET_NAME, Key=folder)
        logging.info(f"Criada pasta {folder}")

logging.info(f"Execução finalizada com êxito.")
```

Esse script realiza as seguintes etapas:
1. Configura o logger para registrar eventos em um arquivo de log. Que será salvo na pasta `logs/` do container, mas que será mapeada para a pasta `logs/` do host, para facilitar o acesso.
2. Lê as variáveis de ambiente do arquivo `.env`.
3. Inicia uma sessão do boto3 com o perfil AWS especificado. Abordarei melhor o método de autenticação mais adiante.
4. Cria o bucket S3 na região especificada.
5. Cria a estrutura de pastas dentro do bucket, conforme definido na variável de ambiente `S3_FOLDERS`.
6. Registra eventos importantes no arquivo de log, como a criação do bucket e das pastas.

### Ingestão dos Dados Locais

O segundo passo foi fazer o upload do arquivo `movies.csv` para o bucket S3 criado na etapa anterior. A estrutura da pasta [`local_ingestion`](/local_data_ingestion/local_ingestion/) é semelhante à da etapa anterior:

#### Dockerfile
```Dockerfile
FROM python:3.10-slim

WORKDIR /scripts
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
```

Dockerfile idêntico ao da etapa anterior, com a mesma função. Neste cenário, ele irá copiar a pasta `data/` para dentro do container, que conterá o arquivo `movies.csv`.

#### Variaveis de ambiente (`.env`)
Novamente, este arquivo não contém informações sensíveis, apenas define informações necessárias para a ingestão dos dados. 

#### Script de Ingestão dos Dados (`main.py`)
```python
import polars as pl
import logging
import io
from dotenv import load_dotenv
import os
import boto3
from datetime import datetime

# Configurando logger
logging.basicConfig(filename='logs/local_ingestion.log', 
                    filemode='w', 
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', 
                    level=logging.INFO)

# Lendo variáveis de ambiente
load_dotenv()

AWS_PROFILE = os.getenv("AWS_PROFILE")
AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")
LOCAL_FILE_PATH = os.getenv("LOCAL_FILE_PATH")
BUCKET_DESTINATION_PATH = os.getenv("BUCKET_DESTINATION_PATH")
FILE_NAME = os.getenv("FILE_NAME")

logging.info(f"Variáveis de ambiente lidas.")

df = pl.read_csv(
    LOCAL_FILE_PATH,
    separator='|',
    null_values='\\N'
)

logging.info(f"DataFrame carregado com sucesso. Tamanho estimado: {df.estimated_size('mb'):.2f} MB")

df_horror = df.filter(
    pl.col('genero').str.contains("(?i)Horror")
)

buffer = io.BytesIO()
df_horror.write_csv(buffer)
buffer.seek(0)

logging.info(f"DataFrame filtrado salvo em um buffer de memória com tamanho: {buffer.getbuffer().nbytes / (1024*1024):.2f} MB")

# Inicializando sessão S3
session = boto3.Session(profile_name=AWS_PROFILE)
s3 = session.client("s3")

# Destino do arquivo dentro do bucket
# /Raw/Local/CSV/YYYY/MM/DD/movies.csv
today = datetime.today()
year = today.year
month = f"{today.month:02d}"
day = f"{today.day:02d}"

object_key = f"{BUCKET_DESTINATION_PATH}{year}/{month}/{day}/{FILE_NAME}"

print(object_key)

# Enviar para o S3
s3.put_object(
    Bucket=S3_BUCKET_NAME,
    Key=object_key,
    Body=buffer.getvalue()
)
logging.info(f"DataFrame exportado para s3://{S3_BUCKET_NAME}/{object_key}")

logging.info(f"Execução finalizada com êxito.")
```

Esse script realiza as seguintes etapas:
1. Configura o logger para registrar eventos em um arquivo de log.
2. Lê as variáveis de ambiente do arquivo `.env`.
3. Carrega o arquivo `movies.csv` em um DataFrame do Polars, utilizando `|` como separador e tratando `\N` como valores nulos. A utilização do Polars se motivou pela sua performance para manipulação de grandes volumes de dados (não que seja o caso aqui, mas quis testar a biblioteca simulando um cenário mais próximo da realidade).
4. Filtra o DataFrame para incluir apenas filmes do gênero "Horror".
5. Salva o DataFrame filtrado em um buffer de memória.
6. Inicializa uma sessão do boto3 com o perfil AWS especificado.
7. Define o destino do arquivo dentro do bucket, organizando-o em uma estrutura de pastas baseada na data atual da ingestão. De forma que o arquivo será salvo em no caminho `/Raw/Local/CSV/YYYY/MM/DD/movies.csv` do bucket S3.
8. Envia o conteúdo do buffer para o bucket S3 no caminho definido.

### Orquestração com Docker Compose

Para facilitar a execução dos containers, utilizei o Docker Compose. O arquivo `docker-compose.yml` é o seguinte:

```yaml
version: "3.9"

services:
  bucket_setup:
    build:
      context: ./bucket_setup
    container_name: bucket_setup
    env_file: ./bucket_setup/.env
    volumes:
      - ./bucket_setup:/scripts
      - ~/.aws:/root/.aws:ro
      - ./logs:/scripts/logs
    command: python main.py

  local_ingestion:
    build:
      context: ./local_ingestion
    container_name: local_ingestion
    env_file: ./local_ingestion/.env
    volumes:
      - ./local_ingestion:/scripts
      - ~/.aws:/root/.aws:ro
      - ./logs:/scripts/logs
    depends_on:
      - bucket_setup
    command: python main.py
```

Nele, definimos dois serviços: `bucket_setup` e `local_ingestion`. Cada serviço é construído a partir do respectivo Dockerfile e utiliza o arquivo `.env` correspondente para definir as variáveis de ambiente.

Ambos os serviços montam volumes para:
- O diretório do script, para facilitar o desenvolvimento e testes.
- O diretório `~/.aws`, para permitir que o boto3 utilize as credenciais e configurações do AWS CLI já existentes no host. Isso é feito de forma somente leitura (`ro`), para garantir a segurança das credenciais. **Vale lembrar que essa abordagem só funciona se o AWS CLI já estiver configurado e com um login recente na máquina host.**
- O diretório `./logs`, para armazenar os logs gerados pelos scripts.

O serviço `local_ingestion` depende do serviço `bucket_setup`, garantindo que o bucket seja criado antes de tentar fazer o upload dos dados.

### Build e Run

Inicialmente é utilizado o comando `docker compose build` para construir as imagens dos containers. Após a construção, o comando `docker compose up` inicia os containers e executa os scripts.

![](../Evidencias/desafio/build.png)
*Build com docker compose*

![](../Evidencias/desafio/run.png)
*Execução com docker compose*

É possível observar que os dois containers foram iniciados e executaram os scripts com sucesso.

### Logs de execução

Os logs de execução são armazenados na pasta `logs/` do host, facilitando o acesso e a análise dos eventos registrados durante a execução dos scripts.

![](../Evidencias/desafio/logs_create_bucket.png)
*Logs do script de criação do bucket*

![](../Evidencias/desafio/logs_local_ingestion.png)
*Logs do script de ingestão dos dados locais*

Estes logs mostram que ambos os scripts foram executados com sucesso e, acessando o console da AWS, podemos verificar que o bucket foi criado e o arquivo `movies.csv` foi carregado corretamente.

![](../Evidencias/desafio/bucket_criado.png)

![](../Evidencias/desafio/movies_csv_bucket.png)
*No topo da print, vemos o arquivo `movies.csv` dentro do bucket S3, no caminho definido no script de ingestão.*

## Ingestão dos Dados do TMDB API para o Bucket S3 com AWS Lambda

Nessa etapa, o objetivo foi fazer a ingestão dos dados do TMDB API para o bucket S3 criado na etapa anterior. A execução do script de ingestão se dá através de uma função do AWS Lambda.

### Script de Ingestão dos Dados do TMDB API (`lambda_function.py`)

```python
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from random import choices
from string import ascii_letters
import json
import boto3
import os

API_KEY = os.environ.get("TMDB_API_KEY")
BASE_URL = 'https://api.themoviedb.org/3'
DISCOVER_ENDPOINT = '/discover/movie'

s3_client = boto3.client("s3")
BUCKET_NAME = "data-lake-rafael-ferrao"

# Parâmetros base
params_base = {
    'primary_release_date.gte': '2009-01-01',
    'primary_release_date.lte': '2025-10-01',
    'with_genres': 27,        # ID "Horror"
    'vote_count.gte': 40,
    'sort_by': 'primary_release_date.asc',
    'language': 'en-US',
    'api_key': API_KEY,
}

def fetch_page(page: int):
    """Busca uma página de resultados e retorna os IDs dos filmes"""
    params = {**params_base, 'page': page}
    try:
        response = requests.get(f"{BASE_URL}{DISCOVER_ENDPOINT}", params=params, timeout=10)
        data = response.json()
        ids = [movie['id'] for movie in data.get('results', [])]
        return page, ids, data.get('total_pages', 1)
    except Exception as e:
        print(f"Erro na página {page}: {e}")
        return page, [], 0

def fetch_movie_details(movie_id: int):
    """Busca detalhes de um filme pelo ID"""
    try:
        response = requests.get(f"{BASE_URL}/movie/{movie_id}", params={'api_key': API_KEY, 'append_to_response': 'credits'}, timeout=10)
        return response.json()
    except Exception as e:
        print(f"Erro ao buscar detalhes do filme {movie_id}: {e}")
        return {}

def get_movies_id():
    """Busca todos os IDs de filmes de terror"""
    _, _, total_pages = fetch_page(1)
    print(f"Total de páginas: {total_pages}")

    horror_movies_id = []
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(fetch_page, page) for page in range(1, total_pages + 1)]
        for future in as_completed(futures):
            page, ids, _ = future.result()
            horror_movies_id.extend(ids)
    return horror_movies_id

def code_timestamp():
    """Gera nome de arquivo único"""
    code = ''.join(choices(ascii_letters, k=3))
    timestamp = datetime.today().strftime("%H_%M_%S")
    return f"{code}-{timestamp}".lower()

def save_json_to_s3(data, prefix):
    """Salva JSON no bucket S3 no caminho com data"""
    filename = code_timestamp() + ".json"
    today = datetime.today()
    key = f"Raw/TMBD/JSON/{today.year}/{today.month:02d}/{today.day:02d}/{filename}"
    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=json.dumps(data, indent=4).encode("utf-8"),
        ContentType="application/json"
    )
    print(f"Arquivo salvo em s3://{BUCKET_NAME}/{key}")

def dump_horror_movies(movies_ids: list, batch_size: int = 100):
    """Busca detalhes dos filmes e salva em lotes no S3"""
    for i in range(0, len(movies_ids), batch_size):
        id_subset = movies_ids[i:i + batch_size]
        horror_movies = []

        with ThreadPoolExecutor(max_workers=4) as executor:
            futures = [executor.submit(fetch_movie_details, id) for id in id_subset]
            for future in as_completed(futures):
                movie_json = future.result()
                horror_movies.append(movie_json)

        save_json_to_s3(horror_movies, "Raw/TMBD/JSON")

def lambda_handler(event, context):
    """Handler do Lambda"""
    movies_id = get_movies_id()
    dump_horror_movies(movies_id, batch_size=100)
    return {"status": "success", "total_movies": len(movies_id)}
```

Esse script realiza as seguintes etapas:
1. Define as variáveis e configurações iniciais, incluindo a chave da API do TMDB, o endpoint base e o cliente S3.
2. Define funções para buscar páginas de resultados, obter id's de filmes com certos critérios, e com esses id's, realiza requisições para obter detalhes completos dos filmes.
3. Utiliza `ThreadPoolExecutor` para realizar requisições de forma concorrente, melhorando a performance. **Isso acelera muito o processo de obtenção dos dados, diminuindo o tempo de ocioso das requisições**.
4. Salva os dados obtidos em arquivos JSON no bucket S3, organizando-os em uma estrutura de pastas baseada na data atual da ingestão.

### Critério de seleção dos Filmes

```python
params_base = {
    'primary_release_date.gte': '2009-01-01',
    'primary_release_date.lte': '2025-10-01',
    'with_genres': 27,        # ID "Horror"
    'vote_count.gte': 40,
    'sort_by': 'primary_release_date.asc',
    'language': 'en-US',
    'api_key': API_KEY,
}
```
Esses parâmetros foram definidos para garantir que os filmes selecionados atendam aos seguintes critérios:
- **Gênero:** Terror (ID 27).
- **Data de Lançamento:** Entre 1º de janeiro de 2009 e 1º de outubro de 2025. Isso cobre um período antes e depois da fundação da A24 em 2012.
- **Número Mínimo de Votos:** Pelo menos 40 votos, isso ajuda a diminuir o volume de filmes, eliminando "ruídos" de filmes com pouca relevância (que podem ser filmes feitos por estudantes, curtas-metragens, etc). Posteriormente, esse critério pode ser reutilizado e ajustado conforme a necessidade de aumentar a seletividade desses dados na análise.

### Geração dos nomes dos arquivos
A função `code_timestamp()` gera nomes de arquivos únicos para cada arquivo JSON salvo no bucket S3. Ela combina três letras aleatórias com um timestamp baseado na hora atual, garantindo que cada nome de arquivo seja distinto. Assim, têm-se o formato `xxx-HH_MM_SS.json`, isso ajuda a evitar colisões de nomes de arquivos.

Fiz com inspiração nos nomes de arquivos que foram dados de exemplo na descrição do desafio.

### Endpoints
- **Discover Movies:** `https://api.themoviedb.org/3/discover/movie` - Utilizado para buscar listas de filmes com base em critérios específicos. Com os resultados dessa endpoint, obtemos os IDs dos filmes que atendem aos critérios definidos.
- **Movie Details:** `https://api.themoviedb.org/3/movie/{movie_id}` - Utilizado para buscar detalhes completos de um filme específico, incluindo informações adicionais como elenco e equipe técnica. Com a lista de id's dos filmes selecionados, fazemos requisições a essa endpoint para obter os dados detalhados de cada filme.

### Batch Ingestion
Para otimizar o processo de ingestão dos dados, implementei a funcionalidade de ingestão em lotes (batch ingestion). A função `dump_horror_movies()` divide a lista de IDs dos filmes em lotes menores (definidos pelo parâmetro `batch_size`, que está configurado para 100). Assim, cada arquivo JSON salvo no bucket S3 contém os detalhes de até 100 filmes. Isso ajuda a gerenciar melhor o uso de memória da execução do Lambda e organiza os dados de forma mais eficiente no bucket S3.

### Configuração do AWS Lambda

#### Criando a função Lambda

Através do console da AWS, criei uma nova função Lambda com o runtime Python 3.10. A função foi nomeada como `tmdb_ingestion`.

![](../Evidencias/desafio/criando_lambda.png)

#### Edição do Script

Para trabalhar com o script no AWS Lambda, utilizei a integração do Lambda com o VSCode, facilitando a edição e o deploy do código. Sou apegado ao meu ambiente de desenvolvimento local e sempre gosto quando alguma ferramenta apresenta essa interface com a IDE.

![](../Evidencias/desafio/vscode_lambda.png)

#### Configuração das Variáveis de Ambiente

Na seção de configuração da função Lambda, adicionei a variável de ambiente `TMDB_API_KEY`, que contém a chave da API do TMDB. Essa chave é necessária para autenticar as requisições feitas ao TMDB API.

![](../Evidencias/desafio/lambda_env.png)
*Chave da API do TMDB configurada como variável de ambiente, censurada na print*

#### Configurando as Permissões (IAM Role) para o Lambda

A função Lambda precisa de permissões para acessar o bucket S3 e realizar operações de escrita. Para isso, criei uma nova política IAM com as permissões necessárias e a anexei à role padrão do Lambda.

![](../Evidencias/desafio/politicas_iam.png)

![](../Evidencias/desafio/politica_atribuida.png)

#### Configuração da Memória e Timeout
Para garantir que a função Lambda tenha recursos suficientes para processar os dados, configurei a memória para 1024 MB e o timeout para 15 minutos. 

Ciente que quando utilizamos múltiplas threads, há um *overhead* no uso de memória, acabei optando por um valor mais alto para evitar que a função seja interrompida prematuramente. No entanto, ao fim da execução percebi que superestimei o uso da memória. E o tempo de execução foi extremamente baixo em comparação ao timeout configurado. No entanto, isso não afetou o resultado final, e nem gerou grandes custos, visto que a função foi executada em poucos segundos.

![](../Evidencias/desafio/config_lambda.png)

#### Criando e adicionando a Layer Requests

O AWS Lambda não inclui a biblioteca `requests` por padrão. Para utilizar essa biblioteca, criei uma Layer personalizada que contém a biblioteca `requests` e suas dependências.

Para isso, usei uma imagem Docker com o Python 3.10, instalei a biblioteca `requests` em um diretório específico do container, criei um arquivo ZIP com esse diretório e exportei-o localmente.

Utilizei os comandos dentro do container para instalar a biblioteca e criar o arquivo ZIP:

```bash
mkdir python

pip install requests -t python/

apt-get update && apt-get install -y zip

zip -r9 /var/task/requests_layer.zip python
```

![](../Evidencias/desafio/layer_1.png)
*Execução do container e instalação da biblioteca*

![](../Evidencias/desafio/layer_2.png)
*Instalando o pacote zip*

![](../Evidencias/desafio/layer_3.png)
*Zip exportado localmente*

Após isso, criei uma nova Layer no console do AWS Lambda, fazendo o upload do arquivo ZIP gerado. A Layer foi nomeada como `requestsLayer`.

![](../Evidencias/desafio/layer_4.png)

### Executando a Função Lambda

Com tudo configurado, executei a função Lambda manualmente através do console da AWS. A execução foi bem-sucedida, e a função processou os dados conforme esperado.

![](../Evidencias/desafio/exec_lambda.png)

A saída da execução foi a seguinte:

```json
Status: Succeeded
Test Event Name: TmbdIngestionEvent

Response:
{
  "status": "success",
  "total_movies": 3008
}

Function Logs:
START RequestId: bc63b83f-5361-4b6d-a220-cddc68c57294 Version: $LATEST
Total de páginas: 151
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/bvg-06_29_45.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/bjd-06_29_48.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/uyn-06_29_51.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/tlj-06_29_53.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/zxv-06_29_56.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/aft-06_29_59.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/ehr-06_30_02.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/jsx-06_30_05.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/wsg-06_30_08.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/rbm-06_30_11.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/udq-06_30_14.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/vci-06_30_16.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/cyd-06_30_19.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/eil-06_30_22.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/ien-06_30_25.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/xju-06_30_28.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/uaw-06_30_31.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/upf-06_30_34.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/vcy-06_30_37.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/rvc-06_30_40.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/ryw-06_30_43.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/bio-06_30_46.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/clz-06_30_48.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/tjd-06_30_51.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/knk-06_30_54.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/qwl-06_30_57.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/rox-06_31_00.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/rsf-06_31_03.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/ute-06_31_06.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/tmd-06_31_09.json
Arquivo salvo em s3://data-lake-rafael-ferrao/Raw/TMBD/JSON/2025/09/26/srf-06_31_10.json
END RequestId: bc63b83f-5361-4b6d-a220-cddc68c57294
REPORT RequestId: bc63b83f-5361-4b6d-a220-cddc68c57294	Duration: 91096.36 ms	Billed Duration: 91678 ms	Memory Size: 1024 MB	Max Memory Used: 139 MB	Init Duration: 581.54 ms

Request ID: bc63b83f-5361-4b6d-a220-cddc68c57294
```

É possível observar que a função foi executada com sucesso, processando um total de 3008 filmes de terror e salvando os dados em vários arquivos JSON no bucket S3.

### Visualizando os Dados no Bucket S3

Acessando o console do AWS S3, podemos ver os arquivos JSON salvos no bucket, organizados na estrutura de pastas definida no script.

![](../Evidencias/desafio/lambda_upload.png)