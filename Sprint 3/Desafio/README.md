# Desafio: Dockerizando uma Aplicação de ETL e Analytics

<p align="center">
  <img src="https://img.shields.io/badge/Status-Concluído-brightgreen">
  <img src="https://img.shields.io/badge/Tecnologia-Docker-blue">

</p>

> Este README documenta o processo de resolução do desafio. Desenvolver uma aplicação dockerizada que realiza ETL e geração de gráficos/relatórios.

## :open_book: Índice

- [:dart: O Desafio](#dart-o-desafio)
- [:hammer_and_wrench: Ferramentas e Tecnologias](#hammer_and_wrench-ferramentas-e-tecnologias-utilizadas)
- [:rocket: Como Replicar o Resultado](#rocket-como-replicar-o-resultado)
- [:clipboard: Etapas do Projeto](#clipboard-etapas)
  - [Etapa I - ETL: Limpeza e Tratamento dos Dados](#etapa-i---etl-limpeza-e-tratamento-dos-dados)
  - [Etapa II - JOB: Geração de Gráficos e Relatórios](#etapa-ii---job-geração-de-gráficos-e-relatórios)
  - [Etapa III - Dockerização](#etapa-iii---dockerização)
  - [Etapa IV - Extras e Desafios Enfrentados](#etapa-iv---extras-e-problemas-enfrentados)


## :dart: O Desafio

Para este desafio, foi necessário desenvolver uma aplicação docker que executa dois services: um que realiza o ETL em um conjunto de dados, e outro que gera gráficos e relatórios a partir dos dados processados.

### Entregáveis:
1. Dois arquivos `.py`:
   - `etl.py`: Script para limpar/transformar os dados.
   - `job.py`: Script para gerar gráficos/relatórios.
2. Um arquivo `Dockerfile` para cada etapa (etl e job).
3. Um arquivo `docker-compose.yml` contendo a resolução do problema proposto.
4. Um arquivo `.csv` após o processo de limpeza.
5. Um arquivo `.txt` com as respostas dos questionamentos da etapa 5.
6. Duas imagens de gráficos geradas no formato `.png`.


Os objetivos eram:
1. **ETL: Limpar e tratar os dados**: Lidar com caracteres especiais, transformação de colunas, limpeza de dados inconsistentes.
2. **JOB: Responder questões textuais e gerar gráficos**: Gerar as respostas textuais em um arquivo `.txt` e criar gráficos para as análises solicitadas.
3. **Dockerização**: Garantir que ambos os scripts possam ser executados em containers Docker, facilitando a portabilidade e a replicação do ambiente.


## :hammer_and_wrench: Ferramentas e Tecnologias Utilizadas

- **Linguagem:** Python
- **Bibliotecas/Ferramentas:** Pandas, Matplotlib, Seaborn, PrettyTable, Regex, Logging
- **Editor:** VSCode
- **Containerização:** Docker

## :rocket: Como Replicar o Resultado

1. Clone este repositório:
   ```bash
   git clone https://github.com/RafaelFerrao/PB-RAFAEL-FERRAO.git
   ```
2. Navegue até o diretório do desafio:
   ```bash
   cd Sprint\ 3/Desafio
   ```
3. Execute o comando para buildar e executar os containers:
   ```bash
   docker compose up --build
   ```

## :clipboard: Etapas

### Etapa I - ETL: Limpeza e Tratamento dos Dados

1. **Importação das Bibliotecas Necessárias**: Para resolver o desafio, foram importadas bibliotecas essenciais como `pandas` para manipulação de dados, `re` para expressões regulares (regex), `Path` para melhorar o manuseio de caminhos de arquivos.
2. **Configuração do Logger**: Foi configurado um logger para registrar o progresso e os erros durante a execução do script, facilitando a depuração e o monitoramento do processo. Os arquivos de log do ETL são salvos em [`etl.log`](/logs/etl.log).
3. **Leitura do Arquivo CSV**: Por padrão, o script `etl.py` lê o primeiro arquivo CSV encontrado na pasta `volumes/raw`. Isso permite que o usuário modifique o arquivo CSV a ser lido sem precisar alterar o código.
4. **Funções de Limpeza e Transformação**: O arquivo [`concert_tours_by_women.csv`](/volume/raw/concert_tours_by_women.csv) contem diversas strings com caracteres especiais, provavelmente devido a ser um webscraping de wikipedia (É possível perceber isso pelos colchetes `[]` que aparecem em diversas strings). Para tratar esses dados, foram implementadas funções específicas:
    - **Limpeza de Strings**: Função `clear_string` que remove **todos** os caracteres entre colchetes `[` e `]`, além dos próprios colchetes, e mantém apenas caracteres alfanuméricos e espaços.
    - **Transformação de Colunas**: Função `clean_data`.
      - Remove colunas desnecessárias
      - Aplica a função `clear_string` às colunas do DataFrame.
      - Extrai o `Start Year` e o `End Year` da coluna `Year(s)` e cria novas colunas para esses valores. Para isso, utilizei um regex que captura os anos no formato `YYYY`. Caso um ano seja "2022-2024", o `Start Year` será `2022` e o `End Year` será `2024`. Se o valor for apenas um ano, como "2023", ambos `Start Year` e `End Year` serão `2023`.
      - Converte algumas colunas para tipos numéricos.
5. **Salvamento dos Dados Processados**: Após a limpeza e transformação, os dados são salvos em um novo arquivo CSV na pasta `volume/processed` com o nome `csv_limpo.csv`.

### Etapa II - JOB: Geração de Gráficos e Relatórios
1. **Importação das Bibliotecas Necessárias**: Foram importadas bibliotecas como `pandas`, `matplotlib` e `seaborn` para manipulação e visualização de dados, e `prettytable` para formatação de tabelas.
2. **Configuração do Logger**: Similar ao script de ETL, foi configurado um logger para registrar o progresso e os erros durante a execução do script. Os arquivos de log do JOB são salvos em [`job.log`](/logs/job.log).
3. **Leitura do Arquivo CSV Processado**: O script `job.py` lê o arquivo `csv_limpo.csv` gerado pelo script de ETL.
4. **Análise e Geração de Relatórios**: O script responde a várias perguntas analíticas sobre os dados, como:
   1. Qual a artista com maior média de faturamento bruto?
   2. Turnê de um ano com maior média de faturamento bruto.
   3. Top 3 turnês com shows mais lucrativos.
   4. Para a artista que mais aparece nessa lista e que tenha o maior somatório de faturamento bruto, criar gráfico de linhas
    que mostra o faturamento por ano da turne (use a coluna Start year).
   5. Total de turnês por ano.
   
   As questões 1, 2 e 3 são respondidas em um arquivo de texto `respostas.txt` na pasta [`volume/output`](/volume/output/). As questões 4 e 5 geram gráficos salvos como imagens PNG nesta mesma pasta.

### Etapa III - Dockerização
1. **Criação dos Dockerfiles**: Foram criados dois arquivos `Dockerfile`, um para cada etapa (ETL e JOB). Cada Dockerfile especifica a imagem base, instala as dependências necessárias e define o comando de entrada para executar os scripts Python.
    ```Dockerfile
    #Exemplo ETL
    FROM python:3.11-slim # Imagem `minimalista` do Python 3.11

    WORKDIR /etl

    COPY . . # Tudo que está na pasta atual (onde está o Dockerfile) será copiado para a pasta /etl no container

    RUN pip install --no-cache-dir -r requirements.txt # Instala as dependências listadas no requirements.txt

    CMD ["python", "etl.py"]
    ```
    Esse também é praticamente o mesmo Dockerfile usado para o JOB, alterando apenas o WORKDIR para `/job` e o comando CMD para `["python", "job.py"]`.

2. **Configuração do Docker Compose**: Um arquivo `docker-compose.yml` foi criado para orquestrar os dois serviços (ETL e JOB). Ele define os volumes para compartilhar dados entre os containers e especifica a ordem de execução, garantindo que o JOB só seja executado após a conclusão do ETL.

    ```yaml
    services:
      etl:
        build: ./etl/
        container_name: etl_container
        volumes:
          - ./volume:/volume
          - ./logs:/logs

      job:
        build: ./job/
        container_name: job_container
        depends_on:
          - etl
        volumes:
          - ./volume:/volume
          - ./logs:/logs
    ```

    Aqui é importante notar que os volumes `./volume` e `./logs` são montados em ambos os containers, permitindo que o JOB acesse os dados processados pelo ETL e que ambos os scripts possam gravar seus logs. 

    A diretiva `depends_on` garante que o container do JOB só inicie após o container do ETL ter sido iniciado, e, embora não garanta que o ETL tenha terminado sua execução, acabou sendo suficiente para esse caso de uso. No pior cenário, o JOB executaria antes do ETL terminar e lançaria um erro, que poderia ser corrigido simplesmente reiniciando e rodando novamente o container do JOB.

### Etapa IV - Extras e Problemas Enfrentados
1. **Registro de Logs**: A funcionalidade de gerar logs foi implementadas para ambos os scripts, acredito que ficou bem implementada para atender as necessidades de um pequeno caso de uso como esse. 

    Durante o desenvolvimento, enfrentei algumas dificuldades de decisão em relação a essa etapa do projeto. Pois, em ambos os diretórios `etl` e `job`, há um arquivo `utils/logger_config.py` que ambos os serviços utilizam para configurar o logger. Isso, no primeiro momento, me fez pensar que eu estava duplicando código, e que ao realizar a manutenção, teria que lembrar de alterar esse arquivo em dois lugares diferentes.

    Então, busquei por alternativas e até encontrei uma: alterar o context do build no `docker-compose.yml` para o diretório raiz. Assim, seria possível usar o `COPY` para copiar o arquivo para ambos os containers, a partir de um único local. Porém, ao falar com a monitora, ela me alertou que isso poderia talvez deixar o build e o próprio comportamento dos Dockerfiles um pouco mais confuso. Então, ela me aconselhou a nesse cenário específico, optar pela simplicidade. Creio que faz sentido, visto que o objetivo principal do desafio era outro.

2. **Organização dos Dados**: Arbitrariamente, optei por dividir o diretório `volume` em três subdiretórios: `raw`, `processed` e `output`. Isso ajuda a manter os dados organizados, separando os dados brutos, os dados processados e os resultados finais (gráficos e relatórios).

    Inicialmente, eu iria criar um volume Read-Only que seria tudo que o ETL poderia acessar, além do diretório onde salva o csv_limpo. Já o JOB teria acesso apenas a este arquivo de saída do ETL, e geraria seus relatórios, cujo o ETL não poderia acesar. Embora essa parecesse uma abordagem interessante, para separar melhor o acesso aos dados, acabei optando, mais uma vez, pela simplicidade. Afinal, este é um desafio de aprendizado.

    Desta forma, acabei optando apenas por utilizar um único volume (para os dados) e organizei-o da seguinte forma:
    - `raw`: Onde está o arquivo CSV original (bruto).
    - `processed`: Onde o ETL salva o arquivo CSV limpo.
    - `output`: Onde o JOB salva os gráficos e o arquivo de respostas.

    Fiquei bem satisfeito com essa estrutura, já tinha visto algo parecido em projetos maiores, e acho que ajuda bastante na organização dos dados. Vi isso no canal do TeoMeWhy justamente em um projeto de ETL, onde ele também exemplificava como organizar dados e o que era a "arquitetura medalhão". Sei que são contextos diferentes, mas como tudo na computação, existem boas ideias/soluções que podem ser adaptadas para diferentes cenários.

3. **Instalação das Dependências**: Optei por criar um ambiente virtual separado para cada script no momento em que fui codar. Ambos com a mesma versão do Python (3.11), porém somente com as bibliotecas necessárias para cada etapa (ao menos era a intenção). 

    Em um projeto simples, isso não surge muito efeito, mas é uma prática extremamente interessante para evitar conflitos de dependências em projetos maiores e complexos. Quase todo projeto dockerizado de Python que vejo, utiliza um `requirements.txt` para listar as dependências. Então, achei interessante seguir essa prática.

---
