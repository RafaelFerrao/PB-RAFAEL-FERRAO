# Desafio: Modelagem de Dados Relacional e Dimensional com Linguagem SQL

<p align="center">
  <img src="https://img.shields.io/badge/Status-Concluído-brightgreen">
  <img src="https://img.shields.io/badge/Tecnologia-SQL-blue">
  <img src="https://img.shields.io/badge/Banco_de_Dados-SQLite-orange">
</p>

> Este README documenta o processo de resolução do desafio. Partindo de uma única tabela não-normalizada, o desafio foi aplicar conceitos de modelagem de dados para criar um **modelo relacional** (normalizado) e, subsequentemente, um **modelo dimensional** otimizado para análises.

## :open_book: Índice

- [:dart: O Desafio](#-o-desafio)
- [:hammer_and_wrench: Ferramentas e Tecnologias](#️-ferramentas-e-tecnologias)
- [:rocket: Como Replicar o Resultado](#-como-replicar-o-resultado)
- [:clipboard: Etapas](#etapas)
  - [Etapa I - Normalização e Modelagem Relacional](#etapa-i---normalização-e-modelagem-relacional)
  - [Etapa II - Modelagem Dimensional](#etapa-ii---modelagem-dimensional)

## :dart: O Desafio

O ponto de partida foi um arquivo `.zip` contendo um banco de dados SQLite com uma única tabela `tb_locacao` **não-normalizada**, que centralizava todas as informações de locações de veículos, clientes, carros e vendedores.

Os objetivos eram:
1.  **Normalizar o banco de dados**, criando um **modelo relacional**.
2.  **Implementar um modelo dimensional**, otimizado para consultas **analíticas** e geração de relatórios.

## :hammer_and_wrench: Ferramentas e Tecnologias Utilizadas

- **Linguagem:** SQL
- **SGBD:** SQLite
- **Editor:** VSCode (com a extensão *SQLite*)
- **Ferramentas de Modelagem:** DBeaver e BRModelo

## :rocket: Como Replicar o Resultado

1.  **Conectar ao Banco de Dados .sqlite:** 
    - O arquivo baixado no `.zip` contém a tabela original `tb_locacao`. Você pode abrir este arquivo no VSCode com a extensão SQLite ou em qualquer outro editor de SQL que suporte SQLite (como o DBeaver).

2.  **Criar e Popular o Modelo Relacional:**
    - O script **[etapa-1/dump.sql](etapa-1/dump.sql)** contém as instruções `CREATE TABLE` para obter a estrutura final normalizada.
    - O script **[etapa-1/populate_db.sql](etapa-1/populate_db.sql)** contém as instruções `INSERT INTO` para migrar os dados da tabela antiga para a nova estrutura.

3.  **Criar o Modelo Dimensional:**
    - O script **[etapa-2/dump.sql](etapa-2/dim.sql)** contém os comandos `CREATE VIEW` para criar as VIEWS que representam as tabelas fato e dimensão.

---
# :clipboard: Etapas

## [**Etapa I - Normalização e Modelagem Relacional**](etapa-1)

### Abordando o problema
Nessa etapa, realizamos a normalização e criamos o modelo relacional do banco de dados. Para isso, utilizei o VSCode com a extensão do SQLite, que me permite conectar ao banco de dados e executar comandos SQL.

Utilizando o comando 
```bash
sqlite3 concessionaria/concessionaria.sqlite ".dump" > dump.sql
```
é possível exportar o **modelo físico** do banco de dados para um arquivo `.SQL`, contendo todas as instruções SQL necessárias para criar a tabela e preenchê-la com os dados. 

Para realizar a normalização, analisei as colunas da tabela original `tb_locacao` e identifiquei que haviam diversas entidades misturadas e dados redundantes. Para exemplo, ao final das inserções existiam 6 registros de um mesmo cliente (`'Cliente vinte e seis'`), que realizara 6 locações diferentes, porém com o mesmo carro e com o mesmo vendedor.
```sql
INSERT INTO tb_locacao VALUES(22,26,'Cliente vinte e seis','Campo Grande','Mato Grosso do Sul','Brasil',5,28000,'MSLUNS1JS76S39','Nissan','Frontier',2022,4,'Diesel',20230125,'8:00',5,600,20230130,'18:00',32,'Vendedora trinta e dois',1,'Mato Grosso do Sul');
INSERT INTO tb_locacao VALUES(23,26,'Cliente vinte e seis','Campo Grande','Mato Grosso do Sul','Brasil',5,38000,'MSLUNS1JS76S39','Nissan','Frontier',2022,4,'Diesel',20230131,'8:00',5,600,20230205,'18:00',32,'Vendedora trinta e dois',1,'Mato Grosso do Sul');
INSERT INTO tb_locacao VALUES(24,26,'Cliente vinte e seis','Campo Grande','Mato Grosso do Sul','Brasil',5,48000,'MSLUNS1JS76S39','Nissan','Frontier',2022,4,'Diesel',20230206,'8:00',5,600,20230211,'18:00',32,'Vendedora trinta e dois',1,'Mato Grosso do Sul');
INSERT INTO tb_locacao VALUES(25,26,'Cliente vinte e seis','Campo Grande','Mato Grosso do Sul','Brasil',5,68000,'MSLUNS1JS76S39','Nissan','Frontier',2022,4,'Diesel',20230212,'8:00',5,600,20230217,'18:00',32,'Vendedora trinta e dois',1,'Mato Grosso do Sul');
INSERT INTO tb_locacao VALUES(26,26,'Cliente vinte e seis','Campo Grande','Mato Grosso do Sul','Brasil',5,78000,'MSLUNS1JS76S39','Nissan','Frontier',2022,4,'Diesel',20230218,'8:00',1,600,20230219,'18:00',32,'Vendedora trinta e dois',1,'Mato Grosso do Sul');
```

#### Análise da Tabela Original
Percebe-se que há uma forte **redundância** de dados, como o nome do cliente, a cidade e o estado, que se repetem em todas as locações. **Além disso, o carro e o vendedor também são os mesmos para todas as locações desse cliente**. O que muda é a data de locação, devolução e de kilometragem do veículo. **As datas, ainda por cima, estão no formato `YYYYMMDD`, sendo armazenadas como números inteiros**, o que não é o ideal para manipulação de datas. 

Optei neste momento por manter o formato original de data, pensando que alguma alteração deste tipo poderia impactar em outras partes do "sistema em produção fictício" desta concessionária. Deixaremos para alterar isso na etapa de modelagem dimensional, onde temos mais liberdade para fazer alterações pensando na usabilidade para o time de analytics.

Por mais que todas as informações estejam em uma única tabela, e haja uma forte redundância de dados, essa tabela parece estar em 1ª Forma Normal (1NF) porque não há grupos repetidos de colunas e todos os valores são atômicos (sem atributos multivalorados).

### Normalização para 2ª Forma Normal (2NF)
No entanto, para que o banco de dados esteja em 2ª Forma Normal (2NF), é necessário remover as dependências parciais, ou seja, **garantir que todos os atributos não-chave dependam da chave primária inteira**. A partir daí, podemos olhar para a tabela e buscar identificar as **entidades** que podem ser separadas em tabelas distintas.

```sql
CREATE TABLE tb_locacao (
  idLocacao       int primary key,
  idCliente       int,
  nomeCliente     varchar(100),
  cidadeCliente   varchar(40),
  estadoCliente   varchar(40),
  paisCliente     varchar(40),
  idCarro         int,
  kmCarro         int,
  chassiCarro     varchar(50),
  marcaCarro      varchar(80),
  modeloCarro     varchar(80),
  anoCarro        int,
  idcombustivel   int,
  tipoCombustivel varchar(20),
  dataLocacao     datetime,
  horaLocacao     time,
  qtdDiaria       int,
  vlrDiaria       decimal(18,2),
  dataEntrega     date,
  horaEntrega     time,
  idVendedor      int,
  nomeVendedor    varchar(15),
  sexoVendedor    smallint,
  estadoVendedor  varchar(40)
);
```

Observando esta tabela, busquei identificar as seguintes entidades e separei seus atributos em tabelas distintas da seguinte forma:
- **tb_cliente**: `idCliente(PK)`, `nomeCliente`, `cidadeCliente`, `estadoCliente`
- **tb_carro**: `idCarro(PK)`, `kmCarro`, `chassiCarro`, `marcaCarro`, `modeloCarro`, `anoCarro`, `idcombustivel`
- **tb_vendedor**: `idVendedor(PK)`, `nomeVendedor`, `sexoVendedor`, `estadoVendedor`
- **tb_locacao**: `idLocacao(PK)`, `idCliente`, `idCarro`, `idVendedor`, `dataLocacao`, `horaLocacao`, `qtdDiaria`, `vlrDiaria`, `dataEntrega`, `horaEntrega`
- **tb_combustivel**: `idcombustivel`, `tipoCombustivel`

Utilizando o mesmo **arquivo `dump.sql`**, criei as novas tabelas, mantendo inicialmente a tabela original de locação como `tb_locacao_old` para preservar os dados originais enquanto fazemos a modelagem relacional.

Agora a nova tabela de locação está em **2ª Forma Normal (2NF)**, pois todos os atributos não-chave dependem da chave primária inteira. Os demais tornaram-se chaves estrangeiras (FK) nas tabelas de locação, carro e vendedor, estabelecendo relacionamentos entre as entidades, que contêm seus próprios atributos dependentes de suas chaves primárias.

### Carro e Combustível
A partir daí, fiz com que a relação entre `Carro`e `Combustível` fosse de **N:N**, ou seja, **um carro pode ter vários tipos de combustíveis e um tipo de combustível pode ser utilizado por vários carros**. Para isso, criei uma tabela intermediária `tb_carro_combustivel` com os campos `idCarro` e `idCombustivel`, ambos como chaves primárias compostas. 

- **tb_carro_combustivel**: `idCarro`, `idCombustivel`

No banco de dados atual, existe o valor `Flex` para o `tipoCombustivel`, ou seja, funciona com gasolina e/ou etanol. Porém, ele não comportaria a possibilidade de um carro funcionar com diesel, etanol e gasolina ao mesmo tempo sem criar uma categoria específica para isso (ou para carros híbridos que utilizem algum combustível + bateria).

Imagine que um cliente deseja locar um carro que funcione com gasolina. No modelo original, o vendedor poderia consultar no sistema todos os carros disponíveis com o tipo de combustível `Gasolina`. No entanto, carros que utilizam mais de um tipo de combustível não poderiam ser consultados, há menos que o vendedor procurasse especificamente por outros valores como `Flex`, `Hibrido`, `Gasolina-Etanol`, o que diminuiria a flexibilidade do sistema.

Então, por conta disso, optei por criar esta tabela intermediária para permitir essa flexibilidade, atendendo melhor às necessidades futuras de expansão do banco de dados e usabilidade do sistema.

### Quilometragem do Carro
A tabela de locação original possuía o campo `kmCarro`, que armazenava a quilometragem do carro no momento da locação. 

No entanto, essa informação parece ser mais **relevante e útil para o carro** do que para a locação em si. Assim, optei por mover esse campo para a tabela `tb_carro`, onde ele pode ser atualizado sempre que o carro for locado e devolvido. 

Essa mudança facilita para que o vendedor consulte a quilometragem atual do carro antes de realizar uma nova locação, o que pode ser útil para precificar o valor da locação ou verificar o estado do veículo.

Por outro lado, **perde-se o histórico de quilometragem** de cada locação. Isso poderia ser armazenado em uma tabela separada, porém, **arbitrariamente** optei por uma resolução simplificada onde a quilometragem atual do carro é armazenada na `tb_carro`.

### Diagrama Entidade-Relacionamento (DER) - Primeira Versão

Realizando a modelagem relacional como descrito acima, chegou-se ao seguinte diagrama entidade-relacionamento, exportado através do DBeaver:

<img src="etapa-1/der_v1.png" width="700">

Onde a tabela `tb_locacao` possui as chaves estrangeiras (FK) para as tabelas `tb_cliente`, `tb_carro`, `tb_vendedor` e `tb_combustivel`. E `tb_carro` possui um relacionamento N:N com `tb_combustivel` através da tabela intermediária `tb_carro_combustivel`.

Essa estrutura já parece estar suficientemente normalizada e organizada para atender às necessidades da concessionária. Porém, a visualização desse DER me permitiu identificar que ainda haviam **dependências transitivas** no cliente quanto a sua **localidade** (`cidadeCliente`, `estadoCliente` e `paisCliente`). E também há uma **redundância** de dados no vendedor, que possui um atributo próprio de `estadoVendedor`.

Portanto, partiu-se para a segunda versão do DER buscando eliminar essas redundâncias e dependências transitivas.

### Normalização para 3ª Forma Normal (3NF)

Para **eliminar as dependências transitivas**, criei as seguintes tabelas adicionais:

- **tb_pais**: `idPais(PK)`, `nomePais`
- **tb_estado**: `idEstado(PK)`, `nomeEstado`, `idPais`
- **tb_cidade**: `idCidade(PK)`, `nomeCidade`, `idEstado`

Onde `cidade` -> `estado` -> `pais`, ou seja, uma cidade possui uma chave estrangeira (FK) para o estado, e o estado possui uma FK para o país.

Assim, a tabela `tb_cliente` foi alterada para remover os atributos `cidadeCliente`, `estadoCliente` e `paisCliente`, que agora são representados pelas tabelas `tb_cidade`, `tb_estado` e `tb_pais`, onde o cliente possui uma FK para a cidade. 

Além disso, a tabela `tb_vendedor` foi alterada para remover o atributo `estadoVendedor`, que agora é representado pela tabela `tb_estado`, onde o vendedor possui uma FK para o estado.

Isso tudo nos levou à seguinte **estrutura final do DER**:

<img src="etapa-1/der_v2.png" width="700">

**É possível chegar a essa estrutura executando o script SQL [`dump.sql`](etapa-1/dump.sql), que contém todos os comandos para a criação do banco de dados com os dados originais, e com as novas tabelas normalizadas e relacionamentos estabelecidos.**

<figure>
<img src="../Evidencias/Desafio/tabelas_criadas.png" width="300">
<figcaption><em>Visualização das tabelas criadas no banco de dados no VSCode (plugin SQLite).</em></figcaption>
</figure>

### Populando as novas tabelas

Uma vez que o banco de dados está normalizado e as tabelas criadas, é necessário popular as novas tabelas com os dados da tabela original `tb_locacao_old`.

Para isso, utilizei alguns `SELECT` sobre a tabela original para extrair os dados das colunas necessárias e inseri-los nas novas tabelas, uma a uma. 

#### Ordem de Inserção das Tabelas
Se existe algum tipo de relacionamento entre as tabelas, **a ordem de inserção torna-se importante**. Pois com a criação de novas tabelas, ao realizar inserções, serão criadas novas chaves primárias (PK) que serão utilizadas como chaves estrangeiras (FK) nas tabelas relacionadas.

Por exemplo, para popular a tabela `tb_cliente`, é necessário **inserir os dados de `nomeCliente`**, da tabela original, e ao mesmo tempo, garantir que **cada cliente tenha um identificador único (`idCliente`) que será utilizado como FK nas tabelas relacionadas**. Mas, o cliente possui um `idCidade`, que já deve existir previamente na tabela `tb_cidade`, que por sua vez possui um `idEstado`, que deve existir na tabela `tb_estado`, e assim por diante... Similarmente isso ocorre nas demais tabelas.

Por tanto, neste exemplo, popula-se a tabela `tb_pais` primeiro, com a informação de `paisCliente` da tabela original, depois a tabela `tb_estado` com `estadoCliente`, e por fim a tabela `tb_cidade` com `cidadeCliente`.

```sql
INSERT INTO tb_pais (nomePais)
SELECT DISTINCT paisCliente
FROM tb_locacao_old;

INSERT INTO tb_estado (nomeEstado, idPais)
SELECT DISTINCT l.estadoCliente, p.idPais
FROM tb_locacao_old l
JOIN tb_pais p ON p.nomePais = l.paisCliente;

INSERT INTO tb_cidade (nomeCidade, idEstado)
SELECT DISTINCT l.cidadeCliente, e.idEstado
FROM tb_locacao_old l
JOIN tb_estado e ON e.nomeEstado = l.estadoCliente;
```
<figure>
<img src="../Evidencias/Desafio/tb_pais_populada.png" width="600">
<figcaption><em>Tabela país populada.</em></figcaption>
</figure>

<figure>
<img src="../Evidencias/Desafio/tb_estado_populada.png" width="600">
<figcaption><em>Tabela estado populada.</em></figcaption>
</figure>

<figure>
<img src="../Evidencias/Desafio/tb_cidade_populada.png" width="600">
<figcaption><em>Tabela cidade populada.</em></figcaption>
</figure>

#### Inserindo a Quilometragem do Carro
A tabela `tb_carro` traz de volta a quilometragem do carro. Na tabela original, o campo `kmCarro` é utilizado para armazenar a quilometragem do carro **no momento da locação**. Como a nossa modelagem alterou este comportamento, precisamos que um carro **tenha uma única quilometragem, sendo a atual quilometragem do carro**. Para isso, precisamos pegar o registro mais recente de quilometragem do carro **ou**, alternativamente, pegar a maior quilometragem registrada para cada carro. Para isso, utilizando o `MAX(kmCarro)` e o `GROUP BY`, podemos obter a **quilometragem mais alta registrada para cada carro**.

```sql
INSERT INTO tb_carro (idCarro, kmCarro, chassiCarro, marcaCarro, modeloCarro, anoCarro)
SELECT idCarro, MAX(kmCarro), chassiCarro, marcaCarro, modeloCarro, anoCarro
FROM tb_locacao_old
GROUP BY idCarro, chassiCarro, marcaCarro, modeloCarro, anoCarro;
```
<figure>
<img src="../Evidencias/Desafio/tb_carro_populada.png" width="600">
<figcaption><em>Tabela carro populada.</em></figcaption>
</figure>

**O script completo para popular as tabelas pode ser encontrado e executado através do arquivo [`populate.sql`](etapa-1/populate_db.sql).**

## [**Etapa II - Modelagem Dimensional**](etapa-2)

Uma vez com o banco de dados normalizado, com a as tabelas criadas, a partir de uma modelagem relacional, e devidamente populadas, podemos partir para a segunda etapa do desafio, que é a modelagem dimensional.

Nesta etapa, o objetivo é criar um modelo otimizado para consultas de relatórios e análises, utilizando uma abordagem de modelagem dimensional. Para isso, utilizamos o conceito de **fatos** e **dimensões**.

A tabela fato é a tabela que contém as informações (sobretudo numéricas) sobre algum evento que ocorreu, neste caso, as locações de veículos. As tabelas dimensão são aquelas que trazem informações descritivas sobre as entidades envolvidas no evento, como clientes, carros, vendedores e combustíveis. 

Minha abordagem foi buscar **minizar a quantidade de tabelas dimensão, e ao mesmo tempo, aumentar a quantidade de informações que elas trazem**. Isso tudo considerando o que poderia ser útil para o time de analytics que irá consultar os dados posteriormente. Assim, dependendo da consulta, apenas um join entre a tabela fato e uma ou duas tabelas dimensão seria o suficiente para obter grandes insights sobre as locações de veículos.

No vídeo de apresentação do desafio, foi sugerido a utilização de **VIEWS** para criar as tabelas dimensão. Então acabei optando por este caminho.

### Diagrama Modelo Dimensional

Este diagrama foi criado utilizando a versão web do BRModelo, pois não consegui utilizar a versão desktop no meu computador (utilizo o Linux Mint e a versão 3.2 apresenta problemas de compatibilidade, com um modo escuro sem contraste).

<img src="etapa-2/diagrama_dimensional.png" width="700">

Acabei optando pelo esquema **Snowflake**, onde as tabelas dimensão são normalizadas, ou seja, possuem relacionamentos entre si. Isso ocorre porque em relação ao carro e combustível, há uma relação N:N, onde um carro pode ter vários tipos de combustíveis e um tipo de combustível pode ser utilizado por vários carros. E não teria como trazer a informação do combustível para a dimensão de carro sem criar uma redundância de dados ou atributos multivalorados. Dei uma pesquisada e vi que desnormalizar as tabelas dimensão é uma prática comum, mas acredito que com o Snowflake consigo atingir o mesmo objetivo sem realizar mudanças drásticas na estrutura das tabelas.

Essa etapa foi um pouco mais desafiadora, pois não tinha muita experiência com modelagem dimensional e não sabia exatamente o que colocar nas tabelas dimensão. De certa forma, as vezes o resultado acabava ficando um pouco similar ao modelo relacional. Porém, o monitor Flávio disse que isso era comum neste primeiro desafio, e que vários estagiários acabavam com esse mesmo sentimento.

### Criando a Tabela Fato

A tabela fato é a tabela que contém as informações sobre os eventos que ocorreram, neste caso, as locações de veículos. Não há tantas informações para serem trabalhadas aqui, mas como eu mencionei anteriormente, a tabela de locação original armazenava as datas como números inteiros, no formato `YYYYMMDD`, o que não é o ideal para manipulação de datas.

Portanto, optei por criar uma VIEW que traz as informações da tabela fato, mas com as datas convertidas para o formato `YYYY-MM-DD`, que é mais amigável para consultas e manipulações de datas e que, posteriormente, pode ser explorada melhor pelo time de analytics.

Para isso, utilizei este trecho de código
```sql
printf('%04d-%02d-%02d', dataLocacao / 10000, (dataLocacao / 100) % 100, dataLocacao % 100) AS dataLocacao
```
para formatar essa data no padrão `YYYY-MM-DD`. Este trecho foi utilizado para ambas as datas de locação e entrega.

### Criando as Dimensões baseadas no Modelo Relacional

Este é um processo que acaba sendo mais de tomada de decisão de projeto do que de codificação. 

Optei por criar as seguintes tabelas dimensão:
- **dim_cliente**: Traz as informações do cliente, como nome, cidade, estado e país. Puxar a cidade, estado e país do cliente é interessante para facilitar a análise de localidade.
- **dim_carro**: Traz as informações do carro, como marca, modelo, ano, chassi e quilometragem.
- **dim_vendedor**: Traz as informações do vendedor, como nome, sexo e estado.

Como já havia mencionado, a relação entre carro e combustível é N:N, então, seguindo a abordagem Snowflake, criei outras tabelas dimensão intermediária que apresentam relacionamentos entre si:
- **dim_combustivel**: Traz as informações do tipo de combustível, como nome e descrição.
- **dim_carro_combustivel**: Serve para unir carro e combustível.

### Criando Novas Dimensões

Além das dimensões baseadas no modelo relacional, comecei a pensar em outras dimensões que poderiam ser úteis para o time de analytics e de que forma elas poderiam ser criadas a partir dos dados já existentes.

#### Localidade (não foi criada)
Inicialmente, pensei em criar uma dimensão de **localidade**. Que traria informações sobre cidade, estago e país. Isso funcionaria se quisessemos analisar a localidade do cliente, por exemplo, que bastaria um join da tabela fato com a dimensão de cliente e a dimensão de localidade. Porém, se eu quisesse analisar a localidade do vendedor, teria uma possível inconsistência, pois o vendedor não possui o atributo de cidade, apenas de estado. Então eu teria que separar a localidade em "cliente" e "vendedor".

Optei então para incluir essas informações diretamente nas dimensões de cliente e vendedor. Apenas para fins de registro, deixei esta "dimensão frustrada" no código, comentada, mas não a utilizei na modelagem final.

#### Data
Então pensei em criar uma dimensão de **data**, que traria informações adicionais sobre a data de locação e entrega dos eventos de locação. Isso poderia ser útil para análises temporais.

Desta forma, criei a tabela dimensão `dim_data`, que traz as seguintes informações:
- `dataCompleta`: Atua como o identificador único da data, no formato `YYYY-MM-DD`.
- `dia`, `mes`, `ano`: Extraídos da data completa.

<br>
<figure>
<img src="../Evidencias/Desafio/views_criadas.png" width="300">
<figcaption><em>Visualização das VIEWS criadas no banco de dados no VSCode (plugin SQLite).</em></figcaption>
</figure>

### Criando atributos adicionais/derivados nas dimensões

#### Região
Como fora explicado anteriormente, utilizei as dimensões de cliente e vendedor para trazer informações de localidade. Como ambos possuem o estado, pensei que seria interessante trazer informações de região, que poderiam ser úteis para análises mais amplas. Para isso, criei uma coluna `regiao` em ambas as dimensões `cliente` e `vendedor` que traz, de maneira categórica, a região do estado.

```sql
CASE
    WHEN e.nomeEstado IN ('Paraná', 'Santa Catarina', 'Rio Grande do Sul') THEN 'sul'
    WHEN e.nomeEstado IN ('São Paulo', 'Rio de Janeiro', 'Minas Gerais', 'Espírito Santo') THEN 'sudeste'
    WHEN e.nomeEstado IN ('Goiás', 'Mato Grosso', 'Mato Grosso do Sul', 'Distrito Federal') THEN 'centroOeste'
    WHEN e.nomeEstado IN ('Bahia', 'Sergipe', 'Alagoas', 'Pernambuco', 'Paraíba', 'Rio Grande do Norte', 'Ceará', 'Piauí', 'Maranhão') THEN 'nordeste'
    WHEN e.nomeEstado IN ('Acre', 'Amazonas', 'Roraima', 'Rondônia', 'Pará', 'Amapá', 'Tocantins') THEN 'norte'
    ELSE 'NA'
END AS regiao
```

#### Sexo do Vendedor
Na tabela de vendedor, há o atributo `sexoVendedor`, que é um `smallint` utilizado para codificar o sexo do vendedor. Para melhorar a análise transformei esta coluna para trazer valores categóricos, como `masculino`, `feminino` e `outro` (ou `nao informado`).
 
```sql
CASE sexoVendedor
  WHEN 0 THEN 'masculino'
  WHEN 1 THEN 'feminino'
  ELSE 'outro'
END AS sexo
```
*Note que o valor `0` foi utilizado para masculino e `1` para feminino, mas não se sabe se essa é a forma como a "equipe que fez o sistema" realizou essa codificação. Aqui arbitrariamente assumi o significado desses valores.*

<figure>
<img src="../Evidencias/Desafio/dim_vendedor.png" width="600">
<figcaption><em>Dimensão vendedor.</em></figcaption>
</figure>

#### Dia da Semana

Na dimensão de `data`, criei uma coluna `diaSemana` que traz o dia da semana em que a locação ocorreu. Isso também pode ser útil para análises de sazonalidade e comportamento dos clientes.

```sql
CASE strftime('%w', printf('%04d-%02d-%02d', dataInt / 10000, (dataInt / 100) % 100, dataInt % 100))
  WHEN '0' THEN 'domingo'
  WHEN '1' THEN 'segunda-feira'
  WHEN '2' THEN 'terca-feira'
  WHEN '3' THEN 'quarta-feira'
  WHEN '4' THEN 'quinta-feira'
  WHEN '5' THEN 'sexta-feira'
  WHEN '6' THEN 'sabado'
END AS diaSemana
```

<br>
<figure>
<img src="../Evidencias/Desafio/dim_data.png" width="600">
<figcaption><em>Dimensão data.</em></figcaption>
</figure>

### Renomeando Colunas

Por fim, um pequeno detalhe, mas que pode ser útil para o time de analytics, foi renomear algumas colunas para que fiquem mais intuitivas e descritivas, de uma forma mais textual.

Por exemplo, na VIEW `fato_locacao`, renomeei a coluna `vlrDiaria` para `valorDiaria`, e `qtdDiaria` para `quantidadeDiaria`. Isso pode facilitar a compreensão dos dados para quem não está familiarizado com a nomenclatura técnica. Além disso, isso também facilita posteriormente a exportação dos dados em CSV, por exemplo. Melhorando a sua leitura em relatórios e dashboards. Isso foi feito com diversas colunas das VIEWS de dimensões.

**O script completo para criar essas VIEWS pode ser encontrado e executado através do arquivo [`dim.sql`](etapa-2/dim.sql).**
