# Desafio: Utilizando o AWS S3 para carregamento e leitura de dados

<p align="center">
  <img src="https://img.shields.io/badge/Status-Concluído-brightgreen">
  <img src="https://img.shields.io/badge/Tecnologia-AWS%20S3-blue">
</p>

> Este README documenta o processo de resolução do desafio. Criação de Bucket, carregamento e leitura de dados com a biblioteca boto3.

## :open_book: Índice

- [:dart: O Desafio](#-o-desafio)
- [:hammer_and_wrench: Ferramentas e Tecnologias](#️-ferramentas-e-tecnologias)
- [:rocket: Como Replicar o Resultado](#-como-replicar-o-resultado)
- [:clipboard: Resolução](#resolução)

## :dart: O Desafio

Para este desafio, devíamos escolher um arquivo `json` ou `csv` do Portal de Dados Abertos no site do gov. Após isso, seguem-se as seguintes etapas.

**Etapa 1** - Criação e carregamento dos dados para um bucket, a partir da utilização da biblioteca boto3. Definição de análises a serem feitas sobre o dataset escolhido.

**Etapa 2**- Leitura dos dados do bucket através do boto3, realização de queries e carregamento dos arquivos resultantes para o mesmo bucket criado anteriormente. Sobre as queries, faz-se necessário o atendimento à algumas *constraints*, sendo estas:

- Uma cláusula que filtra dados usando ao menos dois operadores lógicos;
- Uma função de agregação;
- Uma função condicional;
- Uma função de conversão;
- Uma função de data;
- Uma função de string.


## :hammer_and_wrench: Ferramentas e Tecnologias Utilizadas

- **Linguagem:** Python
- **Bibliotecas:** Pandas, boto3, matplotlib, entre outras...
- **Cloud:** AWS S3

## :clipboard: Resolução

### Escolhendo o dataset

Para a escolha do dataset, acessei o Portal de Dados Abertos, disponível em [dados.gov.br](https://dados.gov.br/). O dataset escolhido para este desafio foi o de **Estatísticas de declarações de importação**, disponível através [deste link](https://dados.gov.br/dados/conjuntos-dados/estatisticas-de-declaracoes-de-importacao). 

Foram baixados 13 arquivos `csv`, compreendendo os dados de declarações de importações, mês a mês, do período de AGO/2024 até AGO/2025.

Estes dataset são consistentes entre si, apresentando as mesmas colunas e com os nomes padronizados. Eles trazem informações interessantes, sobretudo acerca do Valor das Mercadorias no Local de Embarque (VMLE), frete, seguro, e *Free on Board* por kg. Para saber mais, acesse o [conjunto de metadados](https://www.gov.br/receitafederal/dados/estatisticas_di_metadados.pdf).

### **Etapa 1**

#### **Pre-processamento dos dados - Criação de metadados e concatenação dos datasets**

Para poder fazer uma análise mais aprofundada, optei pela utilização de múltiplos datasets, cada um correspondendo às estatísticas de declaração de importação de um mês específico.

Estes dados baixados foram organizados localmente da seguinte maneira:

```
├── data
│   └── raw
│       ├── 2024
│       │   ├── estatisticas_di_2024_08.csv
│       │   ├── estatisticas_di_2024_09.csv
│       │   ├── estatisticas_di_2024_10.csv
│       │   ├── estatisticas_di_2024_11.csv
│       │   └── estatisticas_di_2024_12.csv
│       └── 2025
│           ├── estatisticas_di_2025_01.csv
│           ├── estatisticas_di_2025_02.csv
│           ├── estatisticas_di_2025_03.csv
│           ├── estatisticas_di_2025_04.csv
│           ├── estatisticas_di_2025_05.csv
│           ├── estatisticas_di_2025_06.csv
│           ├── estatisticas_di_2025_07.csv
│           └── estatisticas_di_2025_08.csv

```

É possível perceber que cada arquivo possui um nome informativo acerca do período que representa, por exemplo: o arquivo `estatisticas_di_2024_10.csv` refere-se as declarações de importações realizadas no mês de outubro de 2024.

Assim, utilizando um script, é possível ler cada um destes dataset, realizar processamentos sobre eles, e concatená-los em um único dataset que compreenderá um período mais amplo para análise.

```python
filepaths = glob.glob('data/raw/202*/*.csv')

dataframes_list = []

for path in filepaths:
    # Ler o arquivo
    df_temp = pd.read_csv(path, sep='@')

    # Extrair ano e mês diretamente do nome do arquivo
    filename = os.path.basename(path)  # Pega apenas o nome do arquivo, 'estatisticas_di_YYYY_MM.csv'
    parts = filename.split('_')
    ano = int(parts[2])
    mes = int(parts[3].replace('.csv', ''))

    # Criar uma coluna de data
    data_referencia = pd.to_datetime(f'{ano}-{mes}-01')
    
    df_temp['data_inicio'] = data_referencia.date()
    df_temp['data_fim'] = (data_referencia + pd.offsets.MonthEnd(0)).date()

    df_temp['data_inicio'] = pd.to_datetime(df_temp['data_inicio'], format='%Y-%m-%d')
    df_temp['data_fim'] = pd.to_datetime(df_temp['data_fim'], format='%Y-%m-%d')

    # Adiciona o DataFrame processado à lista
    dataframes_list.append(df_temp)

df = pd.concat(dataframes_list, ignore_index=True)
```

Destrinchando um pouco este código...

`filepaths = glob.glob('data/raw/202*/*.csv')` - A variável filepaths guarda todos os caminhos dos arquivos `.csv` dentro das pastas e subpastas de `raw/`.

Utilizando o método `filename.split('_')`, é possível separar as partes do nome do arquivo separadas pelo *underline*, tendo assim acesso ao ano (`YYYY`) e mês (`MM`).

Em posse dessas informações, é possível realizar a criação de metadados para identificar cada dataset individualmente. Como tudo isso irá ser concatenado, é desejável que ainda possamos acessar o mês de agosto do ano de 2024, por exemplo.

Desta forma, é criada uma `data_referência`, contendo o primeiro dia do mês do dataset correspondente, no formato `YYYY-MM-DD` (neste caso, `MM` sempre é `01`).

Então, para cada dataset, é criado uma coluna com a data de início e data de fim do mês, no formato de datetime. A linha de código `df_temp['data_fim'] = (data_referencia + pd.offsets.MonthEnd(0)).date()` permite obter o último dia do mês, baseado na quantidade de dias do respectivo mês naquele período do datetime.

Por fim, os dataframes são concatenados em um único dataframe

`df = pd.concat(dataframes_list, ignore_index=True)`

que ainda passará por um breve processo de limpeza.

#### **Pre-processamento dos dados - Tratamento dos dados**

Nesta etapa eu realizo, sobretudo, a seleção das colunas mais relevantes para a análise. Também realizo algumas transformações pontuais, pensando na visualização mais *agradável* destes dados posteriormente.

```python
to_keep = ['ncm', 
           'nves', 
           'nves_nm', 
           'pais_origem',
           'data_inicio',
           'data_fim', 
         #   'ume', 
         #   'mes_ano',
           'fob_kg_media_dolar_truncado', 
           'fob_kg_desvio_padrao_dolar_truncado', 
        #    'fob_ume_media_dolar_truncado', 
        #    'fob_ume_desvio_padrao_dolar_truncado', 
           'vmle_soma_dolar_truncado', 
           'peso_liq_soma_truncado', 
        #    'qtd_ume_soma_truncado', 
           'frete_media_dolar_truncado', 
           'frete_desvio_padrao_dolar_truncado', 
           'seguro_media_dolar_truncado', 
           'seguro_desvio_padrao_dolar_truncado']

rename = {
    # Colunas categóricas
    'ncm': 'NCM',
    'nves': 'NVES',
    'nves_nm': 'DESCRICAO_NVES',
    'pais_origem': 'PAIS_ORIGEM',
    'data_inicio': 'DATA_INICIO',
    'data_fim': 'DATA_FIM',

    # FOB por KG
    'fob_kg_media_dolar_truncado': 'FOB_KG_MEDIA(US$)',
    'fob_kg_mediana_dolar_truncado': 'FOB_KG_MEDIANA(US$)',
    'fob_kg_desvio_padrao_dolar_truncado': 'FOB_KG_DP(US$)',

    # VMLE e Peso Líquido
    'vmle_soma_dolar_truncado': 'VMLE_SOMA(US$)',
    'peso_liq_soma_truncado': 'PESO_LIQUIDO_SOMA(KG)',

    # Frete
    'frete_media_dolar_truncado': 'FRETE_MEDIA(US$)',
    'frete_desvio_padrao_dolar_truncado': 'FRETE_DP(US$)',

    # Seguro
    'seguro_media_dolar_truncado': 'SEGURO_MEDIA(US$)',
    'seguro_desvio_padrao_dolar_truncado': 'SEGURO_DP(US$)'
}

df = df[to_keep]
df.rename(columns=rename, inplace=True)

df['NCM'] = df['NCM'].astype(str)
```

Destrinchando um pouco desse trecho de código...

As colunas `ncm`, `nves`, `nves_nm`, `pais_origem`, `data_inicio` e `data_fim` são colunas categóricas.

*Inicialmente, gostaria de esclarecer que fiz as etapas em ordem, então por mais que eu soubesse quais análises faria, ainda não havia explorado a fundo o dataset para prever quais colunas seriam "inúteis" nas análises, algumas acabaram ficando sem utilidade posteriormente. Estarei evidenciando isso a seguir.*

**Colunas Categóricas**

`ncm`: **Código da Nomenclatura Comum do Mercosul**. Este é um código numérico que, em sua estrutura, identifica a mercadoria, possuindo uma estrutura hierárquica bem interessante para classificar e agrupar os produtos.

`nves`: **Código da nomenclatura de valor aduaneiro e estatística**. Esta coluna, na grande maioria das linhas, está preenchida com um valor genérico, no entanto dispensa tratamento pois os "valores ausentes" já estão preenchidos. Não foi utilizada.

`nves_nm`: **Nome da nomenclatura de valor aduaneiro e estatística**. Outra coluna que, muitas vezes, estava preenchida com valores genéricos. Não foi utilizada na análise.

`ume`: **Unidade de medida estatística da NCM**. Algumas mercadorias, dependendo de sua origem, utilizam diferentes unidades de medidas (ex,: quilogramas, litros, unidades...). *Optei por eliminar essa coluna, e todas as demais colunas de UME, pois trabalhar com diferentes unidades de medida poderia complicar a análise*. 

`pais_origem`: **País de origem**. Esta coluna possui o nome dos países de origem das mercadorias importadas. 

***OBSERVAÇÃO: Alguns países possuem nomes um pouco diferentes do que estamos acostumados. Por exemplo, `'China'` aparece como `'CHINA, REPUBLICA POPULAR'`, ou `'COREIA (DO SUL), REPUBLICA DA'` ao invés de `'COREIA DO SUL'`.***

***No entanto, os nomes estão consistentes entre os datasets, e trocá-los ou não seria uma decisão puramente arbitrária. Como há muitos nomes trocados, e possivelmente existe uma questão de compliance envolvida, optei por mantê-los como estão.***

`data_inicio` e `data_fim` são os metadados *datetime* criados na etapa anterior.

**Colunas Numéricas**

Estas colunas possuem, principalmente, medidas descritivas, como **média** e **mediana**, **1º e 3º quartis**, **mínimos** e **máximos**, **somas** e **desvio padrão**.

Assim, optei por manter apenas as medidas de **média**, **mediana**, **soma** e **desvio padrão**, que julguei suficientes para fazer as análises.

Não irei abordar cada medida individualmente, mas sim as informações às quais as medidas se referem.

`fob_kg`: **Free On Board/kg**. Esta informação refere-se ao valor pago por quilograma da mercadoria, descontando outros custos associados a importação. Está em dólares (US$).

`vmle`: **Valor da Mercadoria no Local de Embarque**. Refere-se ao valor integral pago pela mercadoria, incluindo todos os custos associados a importação. Está em dólares (US$).

`peso_liquido`: **Soma do peso líquido, em kg**. *Mais um motivo para não utilizar o UME*.

`seguro`: **Seguro pago pela mercadoria, em US$**.

`frete`: **Valor do frete, em US$**.

**Renomeando e transformando colunas**

Como fora dito anteriormente, renomeei arbitrariamente as colunas para ficar em um formato mais agradável. As colunas originais, como pode ser visto no código, possuiam nomes **extremamente descritivos**, o que é bom. Mas, para simplificar o meu trabalho e a visualização dos dados, optei por **renomeá-las para nomes mais abreviados**. Além disso, deixei todas **padronizadas em letras maiúsculas**.

Por fim, converti a coluna `NCM`, que estava sendo assumida como um `int`, para o tipo `string`.

**Salvando o dataset**

Por fim, o dataset final, pronto para análise, é salvo localmente em [`data/processed/estatisticas_di.csv`](data/processed/estatisticas_di.csv).

#### **Criando o bucket S3**

Nesta etapa, com o arquivo `estatisticas_di.csv` pronto para análise, passo para a criação do bucket, utilizando a biblioteca `boto3` do Python.

Para a autenticação, e utilização das credenciais, utilizei o **AWS CLI + SSO (Single Sign-On)**. Segui o passo-a-passo da própria AWS e fiz as configurações localmente na minha máquina.

![](../Evidencias/Desafio/configurando_sso.png)
*Naturalmente, não censurar as credenciais nessa captura de tela seria um vazamento de dados sensíveis... Sempre vale lembrar que engenharia social e falhas humanas são as principais vulnerabilidades de um sistema.*

Uma vez feita essa configuração local, basta utilizar o comando

```bash
aws sso login --profile <perfil>
```
para realizar a autenticação e gerar um Token de acesso temporário. Achei extremamente **simples de configurar** e **prático de utilizar**. Além de ser o método **recomendado pela própria AWS**.

Com a autenticação feita, podemos partir para a criação do bucket.

```python
session = boto3.Session(profile_name="dev")
s3 = session.client("s3")

bucket_name = "sprint04-rafael-ferrao"
region = "us-east-1"

# Criar bucket
if region == "us-east-1":
    s3.create_bucket(Bucket=bucket_name)
else:
    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={"LocationConstraint": region}
    )

logging.info(f"Bucket {bucket_name} criado com sucesso.")

# Criar a "estrutura" de pastas
folders = [
    "data/csv/",
    "queries/csv/",
    "queries/images/"
]

for folder in folders:
    s3.put_object(Bucket=bucket_name, Key=folder)
    logging.info(f"Criada pasta {folder}")
```

Explicando um pouco do código...

Com a utilização do método de autenticação via SSO, para realizar a conexão da sessão, basta informar o *profile* criado na etapa anterior. Caso muito tempo tenha passado, é necessário executar o comando de login no terminal local para gerar um novo token.
```python
session = boto3.Session(profile_name="dev")
s3 = session.client("s3")
```

Posteriormente, é definido o nome do bucket e a sua região. Por padrão, o método `create_bucket()` cria o bucket na região `us-east-1`. Mas para generalizar o código, adicionei uma pequena condição. Caso a variável da região seja trocada, o método receberá o parâmetro adicional necessário.

```python
bucket_name = "sprint04-rafael-ferrao"
region = "us-east-1"

if region == "us-east-1":
    s3.create_bucket(Bucket=bucket_name)
else:
    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={"LocationConstraint": region}
    )
```

![](../Evidencias/Desafio/bucket_criado.png)
*Visualização do bucket criado na Amazon S3*

**Geração de logs**

É possível reparar há alguns loggings sendo gerados, que foram bem úteis para eu ter certeza que tudo foi executado corretamente. Infelizmente, por um descuido, perdi os logs da execução da Etapa 1. A execução da Etapa 2 acabou sobreescrevendo os logs anteriores e acabei optando por não reexecutar o script de criação dos buckets, por não ter certeza de qual seria o resultado. Lamento pela falha.

**Estrutura de pastas do bucket**

Além de criar o bucket neste script, eu realizo também a criação das pastas e subpastas no bucket, para deixar tudo mais organizado.

```python
folders = [
    "data/csv/",
    "queries/csv/",
    "queries/images/"
]

for folder in folders:
    s3.put_object(Bucket=bucket_name, Key=folder)
    logging.info(f"Criada pasta {folder}")
```

A estrutura de pastas interna do bucket se deu da seguinte maneira:

```
├── data
│   └── csv
├── queries
│   └── csv
│   └── images
```
onde:

`data/csv`: contém o arquivo `.csv` a ser lido e utilizado nas análises.
`queries/csv`: arquivos `.csv` gerados a partir das queries das análises.
`queries/images`: arquivos `.png` das visualizações de gráficos gerados nas análises.

![](../Evidencias/Desafio/estrutura_bucket.png)
*Visualizando a estrutura criada no bucket*

*Observação: Posteriormente, irei explicar os scripts que carregam os arquivos resultantes das análises para o bucket. Optei por enviar os arquivos `.png`, tive cuidado para que a qualidade e peso deles não fossem excessivos. No entanto, como fomos instruídos a não realizar movimentações dos arquivos dos buckets após o carregamento, não tenho 100% de certeza se as imagens lá dentro estão adequadamente carregadas, pois precisaria realizar o seu download para averiguar isso.*

**Carregando o dataset para o bucket**

Com o bucket criado, e com sua estrutura de pastas definidas, agora resta carregar o arquivo `estisticas_di.csv`, que já está processado, pronto para a análise na Etapa 2.

```python
file_name = "data/processed/estatisticas_di.csv"        
object_name = "data/csv/estatisticas_di.csv"

s3.upload_file(file_name, bucket_name, object_name)

logging.info(f"Arquivo {file_name} enviado para o bucket {bucket_name} em {object_name}.")
```

Assim, temos

`file_name` contendo o caminho do arquivo na máquina local (`"data/processed/estatisticas_di.csv"`).

`bucket_name` com o nome do bucket criado na etapa anterior (`"sprint04-rafael-ferrao"`)

e, por fim, `object_name` contém o caminho destino do carregamento do arquivo no bucket (`"data/csv/estatisticas_di.csv"`).

Com essas variáveis definidas, basta executar o método `upload_file()` e o arquivo está carregado.

![](../Evidencias/Desafio/dataset_carregado.png)

Na sequência, define-se a análise, mas, para melhorar a organização deste readme, farei esse passo na próxima etapa.

### **Etapa 2**

#### **Definição das Análises**

A natureza dos dados escolhidos, e pela sua qualidade, há muitas análises que podem ser feitas, considerando contextos econômicos e globais do comércio exterior. Escolhi este dataset justamente porque queria, desde o início, fazer uma análise mais financeira/econômica.

O estudo do cenário de importações no Brasil abre portas para conhecer deficiências estruturais, abrindo oportunidades para intervenções, tanto governamentais, quanto de empresas que podem encontrar oportunidades nestes *gaps* deixados pelo mercado interno.

Inicialmente, procurei me aprofundar um pouco na natureza destes dados, o que não foi tão complexo, dado que o dataset está acompanhado de uma documentação de metadados. Isso facilita muito o entendimento do dados, até para alguém que nunca tenha tido um contato anterior com este contexto. Então, há uma etapa não listada ou evidenciada aqui, que foi o aprofundamento acerca deste tópico. Explorando um pouco o [Conjunto de Metadados](https://www.gov.br/receitafederal/dados/estatisticas_di_metadados.pdf) e o [Portal Único Siscomex](https://portalunico.siscomex.gov.br/classif/#/sumario), obtive um conhecimento mais detalhado destes dados e, a partir daí, surgiram algumas ideias para análise.

Então, para começar a definição das análises, comecei com alguns questionamentos, que guiaram as análises realizadas. Vale lembrar que há diferentes maneiras de se responder a uma mesma pergunta, e inicialmente, eu estabeleci apenas as perguntas. Posteriormente, eu abordarei como as respondi nas análises.

**Quais são os principais países que exportam para o Brasil? Houveram mudanças significativas nessa dinâmica ao longo dos últimos dois semestres?**

Com os dados disponíveis, deve ser relativamente simples de responder a esse questionamento. Aqui é interessante observar como que as importações se comportam em certos períodos do ano, e isso também dá uma visualização geral do déficit que é gerado pelas importações. Além disso, é possível tentar ver como que os acontecimentos impactam nas relações comerciais.

**Quais países apresentam o maior custo logístico de importação no Brasil?**

Como fora abordado anteriormente, temos o `Valor de Mercadoria no Local de Embarque`, que é calculado somando `Free On Board`, `Frete` e `Seguro`. Desta forma, é possível destrinchar estes gastos e analisar o quanto que é gasto com **frete** e **seguro**, que seria um gasto de **custo logístico**. 

Estes dois custos, de certa forma, estão relacionados à diversos fatores, como distância geográfica, instabilidade das rotas marítimas (imagine um cenário onde determinada rota marítima esteja temporariamente bloqueada, por conflitos ou como ocorreu no estreito onde o navio encalhou há alguns anos), riscos de perdas de cargas, expertise da infraestrutura portuária do país de origem, entre muitos outros.

Uma análise interessante é ver quais países apresentam os maiores custos logísticos. Porque isso, novamente, pode gerar um *insight* para procurar por novas alternativas em determinados setores.

**Análise de importações sobre produtos específicos: China vs EUA**

Essa foi uma análise que eu fiquei muito contente com o resultado, pois só fui capaz de chegar até ela por ter estudado bastante o dataset, o contexto dos dados e, sobretudo, o funcionamento do código `NCM` (Código da Nomenclatura Comum do Mercosul).

Irei abordar melhor isso posteriormente, mas basicamente o código NCM identifica uma determinada mercadoria (ou grupo de mercadorias), de maneira hierárquica, partindo de um contexto mais amplo, até chegar ao contexto mais específico. Percebendo isso, pude fazer uma análise bem interessante.

E, no contexto da disputa pela liderança econômica global entre Estados Unidos e China, quis ver o quanto que o Brasil importa de determinados produtos estratégicos, essenciais, ou que possuem uma forte noção de que a origem se dá nessas duas potências.

As categorias de mercadorias foram escolhidas "às cegas", sem ter noção prévia de qual seria o resultado, mas baseado no meu interesse e curiosidade sobre estas questões.

#### **Leitura do dataset**

Com as análises definidas, para poder começá-las de fato, parte-se para a leitura e carregamento de dados, que estão no bucket que foi criada na Etapa 1.

A ideia aqui é não realizar o *download* do `.csv`, mas sim acessá-lo e carregá-lo direto na memória, sem armazená-lo localmente na máquina. Isso faz sentido pois, em casos de um grande volume de dados, essa análise não estaria sendo rodada localmente na máquina, mas sim em uma máquina na nuvem.

Para realizar a leitura do arquivo `estatisticas_di.csv`, do bucket, é utilizado o seguinte script

```python
# Sessão com o perfil SSO
session = boto3.Session(profile_name="dev")
s3 = session.client("s3")

bucket_name = "sprint04-rafael-ferrao"
object_name = "data/csv/estatisticas_di.csv"

# Baixa o objeto em memória
response = s3.get_object(Bucket=bucket_name, Key=object_name)

# Lê o corpo (bytes) e transforma em um buffer
csv_bytes = response["Body"].read()
csv_buffer = io.BytesIO(csv_bytes)

# Carrega direto no pandas
df = pd.read_csv(csv_buffer, sep='@')

logging.info(f"Objeto S3 carregado")
logging.info(f"Colunas do DataFrame: {df.columns.tolist()}")
logging.info(f"Primeiras 5 linhas:\n{df.head().to_string(index=False)}")
```

Explicando um pouco este código...

```python
session = boto3.Session(profile_name="dev")
s3 = session.client("s3")
```
*Realiza a autenticação e conexão da sessão, isso já foi abordado na etapa anterior.*

```python
bucket_name = "sprint04-rafael-ferrao"
object_name = "data/csv/estatisticas_di.csv"
```

Aqui está definido o nome do bucket que será acessado, e o caminho do arquivo, dentro do bucket, a ser lido.

```python
# Baixa o objeto em memória
response = s3.get_object(Bucket=bucket_name, Key=object_name)

# Lê o corpo (bytes) e transforma em um buffer
csv_bytes = response["Body"].read()
csv_buffer = io.BytesIO(csv_bytes)
```
Neste trecho, o código usa o cliente S3 para baixar o objeto do Amazon S3. O retorno é um dicionário com metadados (tamanho, tipo de conteúdo, etc) e o conteúdo real dentro da chave "Body", que neste caso, é o conteúdo do arquivo `.csv` especificado.

O `response["Body"]` é um objeto de streaming, semelhante a um arquivo lido localmente, desta forma, utilizando o método `.read()`, o arquivo é lido e o retorno são os bytes do arquivo. Por se tratar de um csv, estamos lidando com o conteúdo bruto do arquivo, em binário.

Por estar trabalhando com esse streaming de um arquivo que é lido como uma sequência binária, utilizei a biblioteca `io` para criar um buffer em memória, que se comporta como um arquivo carregado diretamente na memória.

Desta forma, conseguimos informar o buffer `csv_buffer` para o método do Pandas, que o armazenará na variável local, realizando a sua leitura como um arquivo csv. 
`df = pd.read_csv(csv_buffer, sep='@')`.

Por fim, são gerados alguns logs para ter o registro e a certeza que o arquivo foi corretamente carregado diretamente na memória. Imprimindo o "head", conseguimos ver logo de cara se tudo ocorreu como o esperado.

![](../Evidencias/Desafio/logs_leitura.png)
*Registro do log de execução do script. É possível atestar que o dataset foi corretamente carregado e armazenado no dataframe*

```python
# 'DATA_INICIO' e 'DATA_FIM' como object, convertendo para datetime
df['DATA_INICIO'] = pd.to_datetime(df['DATA_INICIO'], format='%Y-%m-%d')
df['DATA_FIM'] = pd.to_datetime(df['DATA_FIM'], format='%Y-%m-%d')

# NCM esta sendo lido como int, convertendo para string
df['NCM'] = df['NCM'].astype(str)
```

Aqui repito o passo que já havia feito no pre-processamento, pois ao realizar a leitura dos dados, o Pandas acabou assumindo os tipos incorretos para as colunas. Isso poderia ser evitado salvando o objeto do dataframe em si, utilizando parquet ou algum outro formato deste tipo. Mas, como estamos trabalhando com o `csv`, repeti a conversão dos tipos das colunas.

Aqui há a conversão dos tipos para a análise das queries. Podemos dizer que este é um passo que precedeu todas as queries e, portanto, foi utilizada a **função de conversão**, estando presente nas três análises.

#### **Análises**

Agora, irei explicar as análises realizadas.

**Análise 1 - Evolução Mensal das Exportações para o Brasil (AGO/2024 - AGO/2025)**

*Seleção dos países*

Para essa análise, busquei os 5 países com o maior valor de **VMLE** totalizados no período de AGO/2024 até AGO/2025. Ou seja, neste período de ~1 ano, fiz a soma de TODO o valor gasto com importação, agrupado por país, para todos os dados nesse período. A partir daí, seleciono os 5 países com o maior valor. Desta forma, a visualização seria facilitada posteriormente, pois a presença de muitos países tornaria mais complicada a visualização do gráfico.

*Evolução mensal*

Uma vez selecionados os 5 países para análise, considerando-os como os 5 principais exportadores do período análisado, é realizado um agrupamento por país e mês (`DATA_INICIO`), com a soma do VMLE gasto com todas as mercadorias exportadas, para aquele país, naquele mês.

*Query*

```python
# Inicio de agosto/2024 ate fim de agosto/2025
inicio = '2024-08-01'
fim = '2025-08-31'

df_ultimo_ano = df[(df['DATA_INICIO'] >= inicio) & (df['DATA_FIM'] <= fim)].copy()

# Top 5 paises exportadores no acumulado do período
top_exportadores = (
    df_ultimo_ano.groupby('PAIS_ORIGEM')['VMLE_SOMA(US$)']
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .index
)

df_top_exportadores = df_ultimo_ano[df_ultimo_ano['PAIS_ORIGEM'].isin(top_exportadores)]

# Agrupar por mes e pais
df_mensal = (
    df_top_exportadores.groupby(['DATA_INICIO', 'PAIS_ORIGEM'])['VMLE_SOMA(US$)']
    .sum()
    .reset_index()
)

# Salvar no formato (um país por coluna)
df_mensal_pivot = df_mensal.pivot(
    index="DATA_INICIO", 
    columns="PAIS_ORIGEM", 
    values="VMLE_SOMA(US$)"
).reset_index()

df_mensal_pivot
```

Explicando um pouco da query

```python
inicio = '2024-08-01'
fim = '2025-08-31'
```
Este foi o período analisado. Analisar o dataset completo, sem especificar esse período, daria o mesmo resultado. Mas imaginando que o dataset poderia compreender um período maior, optei por fazer essa seleção. Realizo essa filtragem com

`df_ultimo_ano = df[(df['DATA_INICIO'] >= inicio) & (df['DATA_FIM'] <= fim)].copy()`

Assim, tenho **Uma cláusula que filtra dados usando ao menos dois operadores lógicos**.

```python
top_exportadores = (
    df_ultimo_ano.groupby('PAIS_ORIGEM')['VMLE_SOMA(US$)']
    .sum()
    .sort_values(ascending=False)
    .head(5)
    .index
)
```
Neste código acima, seleciono os 5 países para a análise, com **uma função de agregação**.
`groupby('PAIS_ORIGEM')` agrupa os registro por **país de origem**.
`['VMLE_SOMA(US$)'].sum()` para cada país, soma o **VMLE**.
`.sort_values(ascending=False).head(5)` ordena os registros por ordem decrescente, e retorna os 5 primeiros.

```python
df_top_exportadores = df_ultimo_ano[df_ultimo_ano['PAIS_ORIGEM'].isin(top_exportadores)]

df_mensal = (
    df_top_exportadores.groupby(['DATA_INICIO', 'PAIS_ORIGEM'])['VMLE_SOMA(US$)']
    .sum()
    .reset_index()
)
```

`df_top_exportadores = df_ultimo_ano[df_ultimo_ano['PAIS_ORIGEM'].isin(top_exportadores)]` filtra os dataset original, retornado apenas os registros dos países selecionados, com **uma função de string**.

`groupby(['DATA_INICIO', 'PAIS_ORIGEM'])` realiza o agrupamento de país_mês, e `['VMLE_SOMA(US$)'].sum()` soma o valor total do **VMLE** das mercadorias daquele país, naquele mês em específico.

```python
# Salvar no formato (um país por coluna)
df_mensal_pivot = df_mensal.pivot(
    index="DATA_INICIO", 
    columns="PAIS_ORIGEM", 
    values="VMLE_SOMA(US$)"
).reset_index()
```
E, para ter uma saída em formato csv mais "direta", optei por pivotar o dataframe, de tal maneira que cada país se transforma em uma coluna, com cada registro correspondendo a um mês, contendo os valores do somatório do VMLE para cada país.

**Visualização**

Para a visualização, utilizei um gráfico de linhas. Assim, podemos analisar a série histórica do período. Cada linha corresponde a um país, onde no eixo Y temos o **VMLE**, em US$, e no eixo X o mes correspondente.

![](data/output/Evolucao_Mensal_das_Exportacoes_para_o_Brasil.png)

**Saídas**

- Dataframe "pivotado" exportado para csv.
- Visualização gráfica exportada como png.

**Análise 2 - Ranking de Países por Impacto do Custo Logístico na Importação**

Essa segunda análise busca mensurar o impacto do custo logístico dos países de origem das importações. Essa análise permite visualizar como cada país é afetado por custos de **frete e seguro**, relativo ao valor total que exportam ao Brasil. Isso abre margem para uma busca mais aprofundada pelas causas deste custo mais elevado.

Naturalmente, se o Brasil importa muito mais produtos de grandes potências econômicas, como Estados Unidos e China, é evidente que estes também tenderiam a ter os maiores custos de frete e seguro, caso fizéssemos a análise baseada apenas no "somatório" destes valores. No entanto, isso não diz muita coisa. Se eu importo muito mais mercadorias de A, meus gastos logísticos com A irão acompanhar essa tendência.

Para isso, essa análise buscou realizar o cálculo de um **Custo Logístico Relativo**, assim podendo de fato compreender estes custos de cada país, proporcionalmente ao valor que exportam.

Quando iniciei essa análise, identifiquei dois caminhos: **Razão das Somas** ou **Média das Razões**. Ao fazer os cálculos, os resultados podem ser similares, mas a pergunta que estará sendo feita aos dados muda.

Na sequência, tento exemplificar um pouco disso:

*Cenário A - Razão das Somas*

Primeiro, agregamos os valores por país somando VMLE, FRETE e SEGURO.

Depois, calcula-se a proporção:

( soma(frete)+soma(seguro) ) / soma(vmle)


Isso equivale a calcular (total de frete + seguro) / total do valor da mercadoria por país.

É a razão das somas, ou seja, **considera o país como um "todo consolidado"**. Isso dá mais peso a operações de maior valor, porque está somando antes de dividir.

*Cenário B - Média das Razões*

Primeiro, calculamos a proporção por operação individual.

Depois, tira-se a média dessas proporções por país:

média (  (frete + seguro) / vmle  )

É a média das razões, ou seja, **considera a dispersão entre operações, dando peso igual a cada operação** (independente do tamanho do valor da mercadoria).

**Query**

Explicado os dois caminhos identificados, acabei optando pelo primeiro, pois gostaria de analisar mais o impacto sobre o volume financeiro como um todo, fazendo uma análise mais "ampla". Honestamente, é uma decisão que foi um pouco complicada de tomar. Mas acredito que o resultado ficou satisfatório.

```python
df_custo_logistico = df.copy()

# Agrupar por país e calcular as somas + contagem de operações
df_custo_logistico = (
    df_custo_logistico.groupby("PAIS_ORIGEM")
    .agg(
        VMLE_MEDIA=('VMLE_SOMA(US$)', 'sum'),
        FRETE_MEDIA=('FRETE_MEDIA(US$)', 'sum'),
        SEGURO_MEDIA=('SEGURO_MEDIA(US$)', 'sum'),
        NUM_OPERACOES=('VMLE_SOMA(US$)', 'count') # Sintaxe corrigida
    ).reset_index()
)

# Calcular custo logístico relativo
df_custo_logistico["CUSTO_LOGISTICO_RELATIVO"] = (
    (df_custo_logistico["FRETE_MEDIA"] + df_custo_logistico["SEGURO_MEDIA"]) 
    / df_custo_logistico["VMLE_MEDIA"]
) * 100

df_logistica_filtrado = df_custo_logistico[df_custo_logistico['NUM_OPERACOES'] > 600]

# Ordenar por custo logístico relativo, em ordem decrescente.
df_logistica_filtrado = df_logistica_filtrado.sort_values("CUSTO_LOGISTICO_RELATIVO", ascending=False)

# Top 10
df_logistica_top10 = df_logistica_filtrado.head(10)
```
Explicando a query....

```python
df_custo_logistico = (
    df_custo_logistico.groupby("PAIS_ORIGEM")
    .agg(
        VMLE_MEDIA=('VMLE_SOMA(US$)', 'sum'),
        FRETE_MEDIA=('FRETE_MEDIA(US$)', 'sum'),
        SEGURO_MEDIA=('SEGURO_MEDIA(US$)', 'sum'),
        NUM_OPERACOES=('VMLE_SOMA(US$)', 'count')
    ).reset_index()
)
```

`df_custo_logistico.groupby("PAIS_ORIGEM")` para cada país de origem:
- Soma o valor de mercadorias (`VMLE_SOMA(US$)`), o `frete` e o `seguro`.
- Conta o número de operações (`count`).
- Gera um "dataset resumido por país".

Dessa forma, houve a utilização de **funções de agregação**

```python
df_custo_logistico["CUSTO_LOGISTICO_RELATIVO"] = (
    (df_custo_logistico["FRETE_MEDIA"] + df_custo_logistico["SEGURO_MEDIA"]) 
    / df_custo_logistico["VMLE_MEDIA"]
) * 100
```
Neste trecho de código, foi criada uma coluna para calcular o Custo Logístico Relativo, multiplicado por 100 para obter o valor em percentual para essa métrica nova.

Alguns países possuíam uma quantidade muito baixa de importação, alguns tendo menos de 50 operações, sendo que este dataset compreende um período de mais de um ano. Assim, optei por eliminar um pouco desse ruído, selecionando arbitrariamente o limiar de 600 operações.

`df_logistica_filtrado = df_custo_logistico[df_custo_logistico['NUM_OPERACOES'] > 600]` aqui utiliza-se um **filtro com condição**, mantendo apenas os países com mais de 600 operações neste período.

```python
df_logistica_filtrado = df_logistica_filtrado.sort_values("CUSTO_LOGISTICO_RELATIVO", ascending=False)

# Top 10
df_logistica_top10 = df_logistica_filtrado.head(10)
```
- Ordena para destacar quem tem o maior peso relativo de frete+seguro.
- Gera a lista final com os 10 países com maior custo logístico relativo.

**Visualização**

Para a visualização, foi optado por um gráfico de barras para ilustrar este "top 10".

![](data/output/Ranking_de_Paises_por_Impacto_do_Custo_Logistico_na_Importacao.png)

**Saídas**
- Um arquivo `.csv` do dataframe resultante da query.
- Um arquivo `.png` do gráfico gerado.

**Análise 3 - China vs Estados Unidos - Importações por Classe de Produto**

Para esta análise, explorei a organização hierárquica presente nos códigos `NCM`. Os códigos possuem uma estrutura que permite identificar desde uma categoria mais ampla de mercadorias, até chegar em uma mercadoria (ou grupo) específica.

Por exemplo:

SEÇÃO XVI - MÁQUINAS E APARELHOS, MATERIAL ELÉTRICO, E SUAS PARTES; (...) E SUAS PARTES E ACESSÓRIOS
- Capítulo 85 - Máquinas, aparelhos e materiais elétricos, e suas partes; (...) e acessórios. 
    -  85.06 - Pilhas e baterias de pilhas, elétricas.
        -  8506.50 - De lítio
            - 8506.50.10 - Com volume exterior não superior a 300 cm³

Desta forma, o código `8506.50.10` identifica pilhas e baterias elétricas, de lítio, com volume exterior não superior a 300cm³.

Ao buscar as mercados com o prefixo `85.06`, seria possível encontrar outras pilhas e baterias elétricas, não limitando-se as de lítio.

Compreendendo o funcionamento deste código de identificação, selecionei alguns prefixos para fazer análises destes produtos.

Assim, escolhi analisar as importação de Fertilizantes, Ferro e Aço, Combustíveis, Circuitos, Maquinários, Plásticos e Instrumentos.

Além disso, para simplificar um pouco a visualização da análise, mas ainda assim deixá-la interessante, optei por avaliar apenas como que são as importações dessas classes de produtos entre China e Estados Unidos.

**Query**

```python
# Definição das classes NCM
classes_ncm = {
    "Fertilizantes": {
        "nome_completo": "Capítulo 31 - Adubos (fertilizantes).",
        "prefixo": "31"
    },
    "Ferro e Aço": {
        "nome_completo": "Capítulo 72 - Ferro fundido, ferro e aço.",
        "prefixo": "72"
    },
    "Combustíveis": {
        "nome_completo": "Capítulo 27 - Combustíveis minerais, óleos minerais e produtos da sua destilação; matérias betuminosas; ceras minerais.",
        "prefixo": "27"
    },
    "Circuitos": {
        "nome_completo": "Capítulo 85 - Máquinas, aparelhos e materiais elétricos, e suas partes; aparelhos de gravação ou de reprodução de som, aparelhos de gravação ou de reprodução de imagens e de som em televisão, e suas partes e acessórios.",
        "prefixo": "85"
    },
    "Máquinarios": {
        "nome_completo": "Capítulo 84 - Reatores nucleares, caldeiras, máquinas, aparelhos e instrumentos mecânicos, e suas partes.",
        "prefixo": "84"
    },
    "Plásticos": {
        "nome_completo": "Capítulo 39 - Plástico e suas obras.",
        "prefixo": "39"
    },
    "Instrumentos": {
        "nome_completo": "Capítulo 90 - Instrumentos e aparelhos de óptica, de fotografia, de cinematografia, de medida, de controle ou de precisão; instrumentos e aparelhos médico-cirúrgicos; suas partes e acessórios.",
        "prefixo": "90"
    },
}

resultados = []

# Processamento por classe
for abrev, info in classes_ncm.items():
    prefixo = info["prefixo"]
    df_filtrado = df[df["NCM"].str.startswith(prefixo)]

    # Apenas China e EUA
    df_filtrado = df_filtrado[df_filtrado["PAIS_ORIGEM"].isin(["CHINA, REPUBLICA POPULAR", "ESTADOS UNIDOS"])]

    # Agrupando por país
    paises_valores = df_filtrado.groupby("PAIS_ORIGEM", as_index=False)["VMLE_SOMA(US$)"].sum()

    paises_valores["Classe"] = info["nome_completo"]
    paises_valores["Classe_curta"] = abrev
    resultados.append(paises_valores)

# Concatenando os resultados de cada classe
df_china_eua = pd.concat(resultados, ignore_index=True)
```

Inicialmente, o dicionário `classes_ncm` armazena informações dos prefixos, e suas descrições, para depois adicionar isso como uma informação na visualização. Assim com as descrições, os nomes das categorias de produtos não ficam tão abstratas.

```python
for abrev, info in classes_ncm.items():
    prefixo = info["prefixo"]
    df_filtrado = df[df["NCM"].str.startswith(prefixo)]
```
Para cada classe, filtra os registros cujo `NCM` começa com o prefixo da categoria.
Aqui a utilização da função `.str.startswith()` cumpre o requisito de utilizar **uma função de string**.

`df_filtrado = df_filtrado[df_filtrado["PAIS_ORIGEM"].isin(["CHINA, REPUBLICA POPULAR", "ESTADOS UNIDOS"])]` Mantém só as linhas dos dois países específicados. Utiliza também **uma função de string**, e também é uma **filtragem condicional**, embora sem operadores lógicos explícitos.

`paises_valores = df_filtrado.groupby("PAIS_ORIGEM", as_index=False)["VMLE_SOMA(US$)"].sum()` Calcula o valor total `VMLE_SOMA(US$)` para cada país dentro daquela classe. Aqui entra a **função de agregação** `.sum()`.

```python
paises_valores["Classe"] = info["nome_completo"]
paises_valores["Classe_curta"] = abrev
```
Inclui as informações textuais adicionais para o dataset.

`df_china_eua = pd.concat(resultados, ignore_index=True)` concatena os resultados.

**Visualização**

Utilizei um gráfico de barras agrupadas. Onde cada grupo corresponde a uma classe de produto, e as barras correspondem aos países analisados (China e Estados Unidos).

No eixo Y há o rótulo abreviado da classe de produtos, que eu arbitrariamente defini. No eixo X, há o **VMLE**, US$, gastos com a importação destes produtos, para o respectivo país.

Além disso, adicionei à direita do gráfico um dicionário para contextualizar melhor as classes de produtos abordadas nas análises.

![](data/output/China_vs_Estados_Unidos_Importacoes_por_Classe_de_Produto.png)

**Saídas**
- Arquivo `.csv` do dataframe resultante.
- Arquivo `.png` da imagem gráfica gerada.

#### **Carregamento das saídas das análises para o bucket**

Nesta última etapa, os arquivos de saída das análises são carregados para o bucket criado na Etapa 1 do desafio.

No código abaixo, temos a exportação dos dataframes, como arquivos `.csv`, para a pasta `queries/csv/` do bucket.

```python
# Análise 1: df_mensal_pivot
# Análise 2: df_logistica_top10
# Análise 3: df_china_eua

queries = {
    "Evolucao_Mensal_das_Exportacoes": df_mensal_pivot,
    "Ranking_de_Paises_por_Impacto_do_Custo_Logistico_na_Importacao": df_logistica_top10,
    "China_vs_Estados_Unidos_Importacoes_por_Classe_de_Produto": df_china_eua
}

for name, dataframe in queries.items():
    # Exportar para buffer em memória
    csv_buffer = io.StringIO()
    dataframe.to_csv(csv_buffer, index=False)

    object_key = f"queries/csv/{name}.csv"

    # Enviar para o S3
    s3.put_object(
        Bucket=bucket_name,
        Key=object_key,
        Body=csv_buffer.getvalue()
    )
    logging.info(f"DataFrame exportado para s3://{bucket_name}/{object_key}")

logging.info(f"DataFrames exportados com sucesso")
```
Explicando o código...


```python
queries = {
    "Evolucao_Mensal_das_Exportacoes": df_mensal_pivot,
    "Ranking_de_Paises_por_Impacto_do_Custo_Logistico_na_Importacao": df_logistica_top10,
    "China_vs_Estados_Unidos_Importacoes_por_Classe_de_Produto": df_china_eua
}
```
Este dicionário armazena na chave o nome do arquivo a ser salvo (que posteriormente será concatenado com o ".csv"). E o valor é o dataframe resultante da respectiva análise.

```python
for name, dataframe in queries.items():
    # Exportar para buffer em memória
    csv_buffer = io.StringIO()
    dataframe.to_csv(csv_buffer, index=False)
```

Neste trecho, é criado um buffer para salvar o `.csv` de cada dataframe diretamente nessa memória. Optei por essa abordagem, pois assim não é necessário salvar nada localmente, é tudo salvo em um buffer temporário que, no trecho a seguir:

```python
    s3.put_object(
        Bucket=bucket_name,
        Key=object_key,
        Body=csv_buffer.getvalue()
    )
```
é enviado diretamente diretamente para o bucket. Assim, em momento algum, esses arquivos são salvos localmente, mas sim carregados na memória principal, durante a execução do programa, para depois serem carregados para o bucket.

Após isso, um processo similar é realizado para o carregamento das imagens no bucket. Porém, nesta etapa, para ter um pouco mais de segurança, as imagens são salvas localmente. Após isso elas são enviadas para o bucket, utilizando o seu filepath.

```python
images = {
    "Evolucao_Mensal_das_Exportacoes": 'data/output/Evolucao_Mensal_das_Exportacoes_para_o_Brasil.png',
    "Ranking_de_Paises_por_Impacto_do_Custo_Logistico_na_Importacao": 'data/output/Ranking_de_Paises_por_Impacto_do_Custo_Logistico_na_Importacao.png',
    "China_vs_Estados_Unidos_Importacoes_por_Classe_de_Produto": 'data/output/China_vs_Estados_Unidos_Importacoes_por_Classe_de_Produto.png'
}

for name, file_path in images.items():
    object_key = f"queries/images/{name}.png"

    with open(file_path, "rb") as f:  # Abrir a imagem em modo binário
        s3.put_object(
            Bucket=bucket_name,
            Key=object_key,
            Body=f,
            ContentType="image/png"
        )

logging.info(f"Imagens exportadas com sucesso")
```
A ideia é similar, a chave do dicionário armazena o nome do arquivo, porém o valor é o caminho da imagem na máquina local. O método `put_object()` recebe alguns parâmetros adicionais para auxiliar na identificação do tipo correto do arquivo enviado (`.png`).

![](../Evidencias/Desafio/logs_completo.png)
*Logs gerados a partir da execução dos scripts da Etapa 2, é possível observar que tudo foi corretamente executado.*

**Arquivos carregados no bucket**

![](../Evidencias/Desafio/pasta_queries_bucket.png)
*Subpasta queries, no bucket.*

![](../Evidencias/Desafio/bucket_queries_csv.png)
*Arquivos carregados em /queries/csv*

![](../Evidencias/Desafio/bucket_queries_images.png)
*Arquivos carregados em /queries/images*






