<h1 align="center">Sprint 4 :rocket:</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-EM%20ANDAMENTO-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-AWS%20S3%20Bucket%20%7C%20AWS%20Lambda%20%7C%20AWS%20Athena%20-blue?style=for-the-badge"/>
</p>

---

## :dart: Desafio

> Aqui detalho, através de um README, a resolução do desafio desenvolvido na sprint.

- [Desafio: Utilizando o AWS S3 para carregamento e leitura de dados](Desafio/README.md)

## :seedling: Aprendizados

> Aqui compartilho os **principais** conceitos e ferramentas que revisei ou aprendi durante a realização dos cursos listados na plataforma AI/R Learning.

<details>
<summary><strong>:cloud: AWS Partner: Sales Accreditation (Business)</strong> :white_check_mark:</summary>

Este é um curso que acaba por não ser tão prático ou técnico, mas ainda assim é bem interessante. Já havia tido contato com essa instrutora por conta do curso do Joe Reis de Engenharia de Dados, em parceria com a AWS.

Fiz um extenso resumo no Obsidian como de costume, pois o curso passa uma visão geral sobre as "necessidades" dos clientes da AWS, como (e em qual nível) as migrações para a nuvem acontecem, e onde está o valor para os clientes. 

Além disso, o curso também aborda superficialmente os serviços ofertados pela AWS, de foram bem abstraída: Computação, Armazenamento, Banco de Dados e, Redes e Entrega de Conteúdo, Segurança.

</details>

<br>

<details>
<summary><strong>:cloud: AWS Cloud Economics</strong> :white_check_mark:</summary>

Gostei bastante deste curso, achei os instrutores muito bons e gostei do detalhe de serem instrutores regionais da AWS. O conteúdo foi leve, e ao mesmo tempo bem informativo.

Assim como o curso anterior, este também não é um curso tão prático, ele passa uma visão geral (creio eu que) voltada para parceiros da AWS que buscam conseguir captar clientes para realizar a migração de seus serviços para a nuvem, ou para funcionários da empresa que buscam capacitação para fazer essa intermediação.

Eu sempre tive uma certa noção de como a utilização da nuvem tem potencial, se bem administrada, de trazer economias em relação à infraestrutura *on-premises*. Além disso, também tinha uma certa noção de como facilita e elimina um pouco dos riscos na gestão de recursos, pois é possível contar com uma capacidade de alterar a capacidade dos serviços dinamicamente, enquanto nas soluções *on-premises* pode-se haver o risco de não ter poder computacional suficiente, prejudicando a qualidade do serviço, ou de ter a sub-utilização dos recursos, fazendo com que o valor investido as vezes não corresponda ao retorno.

No entanto, esse curso trouxe outros "atrativos" da nuvem que eu não tinha tanto contato. Nunca havia parado para pensar que a elasticidade e facilidade para alocar ou desalocar recursos, é extremamente útil para empresas que trabalham com diversos projetos de "inovação". Gostei bastante mesmo do exemplo do funil de "projetos", onde uma empresa pode testar, em paralelo, 20 projetos, e ao final ficar somente com 2 daqueles. A nuvem oferece uma flexibilidade para que esse investimento ocorra somente durante o período necessário.

</details>

<br>

<details>
<summary><strong>:cloud: AWS Cloud Quest</strong> :white_check_mark:</summary>

Esse curso gamificado foi o mais extenso que já fizemos até hoje no programa de bolsas. No entanto, achei ele extremamente necessário.

Embora eu não tenha dado muita bola para os elementos de gamificação, achei uma abordagem legal. E o curso foi extremamente importante, pois poder realizar atividades nos laboratórios criados, simulando cenários reais (mesmo que simplificados) foi muito útil para adquirir familiaridade e confiança na plataforma da AWS, antes de mexer "às cegas" no ambiente real e correr o risco de gerar custos.

Sinto que ter feito esse curso me ajudou muito a ter mais facilidade para fazer os exercícios da sprint. No entanto, há alguns cenários que achei complicados, em destaque para o último de VPC (mesmo tendo uma certa quantidade de conhecimento em Redes no meu background).

Mesmo assim, ele traz casos de uso muito interessantes, e por mais que tenha sido um tanto quanto custoso em questão de tempo, foi bem proveitoso. Cada tarefa do curso é realmente um "passo-a-passo" extremamente guiado pela plataforma da AWS, e as seções de DIY em alguns trechos são realmente desafiadores, exigindo que a gente tenha compreendido o contexto da tarefa que estávamos sendo guiados até então.

Abaixo, deixo alguns registros das atividades efetuadas. Uma está em inglês, porque fiz o teste pra ver como ficaria, mas optei por seguir em português, que era o idioma que a plataforma da AWS estava para mim.

![alt text](<Evidencias/Cloud Quest/cloud_quest_1.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_2.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_3.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_4.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_5.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_6.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_7.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_8.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_9.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_10.png>) 

![alt text](<Evidencias/Cloud Quest/cloud_quest_11.png>)

</details>

<br>




## :brain: Exercícios

> Aqui eu discorro acerca dos exercícios que realizei durante os cursos, apresentando as evidências e explicações dos meus passos.

<details>
<summary><h3>:open_file_folder: AWS S3 | AWS Athena | AWS Lambda</h3></summary>

#### **Resumo**
Neste exercício, temos o primeiro contato "real" com a plataforma da AWS, onde damos o pontapé inicial que é a criação de um Bucket no S3. Passo esse que é necessário para a realização das demais atividades na sequência.

Nestes exercícios, colocarei os códigos que tiver para colocar, mas sobretudo colocarei as capturas de tela, como evidências dos passos realizados.

#### **Lab AWS S3**

**1- Criação do bucket**
![Criação do Bucket](<Evidencias/Lab AWS S3/1.png>)
*Bucket criado com o nome `ferraoexemplo.com`, configurações padrões mantidas.*

**2- Bucket criado**
![Bucket Criado](<Evidencias/Lab AWS S3/2.png>)

**3- Ativando a hospedagem de site estático**
![](<Evidencias/Lab AWS S3/3.png>)
*O documento de índice foi nomeado como `index.html`*

**4- Acessando o endpoint: Acesso negado**
![](<Evidencias/Lab AWS S3/4.png>)
*Acesso negado pois o acesso público, por padrão, é bloqueado. Mas é possível ver que a hospedagem está funcional* 

**5- Permitindo o acesso público**
![](<Evidencias/Lab AWS S3/5.png>)

**6- Configurando as políticas de acesso**
![](<Evidencias/Lab AWS S3/6.png>)
*Desta forma, o método get para o acesso ao site estático está liberado*

**7- Upload do arquivo index.html**
![](<Evidencias/Lab AWS S3/7.png>)

```html
<!--index.html-->
    <html xmlns="http://www.w3.org/1999/xhtml" >
    <head>
        <title>Home Page do meu WebSite - Tutorial de S3</title>
    </head>
    <body>
      <h1>Bem-vindo ao meu website</h1>
      <p>Agora hospedado em Amazon S3!</p>
      <a href="nome do arquivo CSV a ser baixado">Download CSV File</a> 
    </body>
    </html>
```

**8- Criação da pasta dados**
![](<Evidencias/Lab AWS S3/8.png>)

**9- Upload do arquivo `nomes.csv` para a pasta dados**
![](<Evidencias/Lab AWS S3/9.png>)

**10- Upload página de erro**
![](<Evidencias/Lab AWS S3/10.png>)

```html
<!--404.html-->
    <html xmlns="http://www.w3.org/1999/xhtml" >
    <head>
        <title>Erro 404 - Not Found</title>
    </head>
    <body>
      <h1>O caminho requisitado não retornou nada. Tente novamente mais tarde ou entre em contato com o administrador.</h1>
    </body>
    </html>
```

**11- Configurando documento de erro**
![](<Evidencias/Lab AWS S3/11.png>)

**12- Teste do endpoint de erro**
![](<Evidencias/Lab AWS S3/12.png>)
*Utilizei o endpoint `/a`, que não existe, para forçar o redirecionamento à página de erro.*

#### **Lab AWS Athena**

**1- Criação da pasta `queries`**
![](<Evidencias/Lab AWS Athena/1.png>)

**2- Definindo a pasta `queries` como saída dos registros das consultas**
![](<Evidencias/Lab AWS Athena/2.png>)

![](<Evidencias/Lab AWS Athena/3.png>)

**3- Criando o database `meubanco`**
![](<Evidencias/Lab AWS Athena/4.png>)

**4- Criação da tabela `pessoas`**
![](<Evidencias/Lab AWS Athena/5.png>)
*Local dos dados de consulta definido para o caminho `ferraoexemplo.com/dados` no bucket*

```SQL
    CREATE EXTERNAL TABLE IF NOT EXISTS meubanco.pessoas (
      Nome STRING,
      Sexo STRING,
      Total INT,
      Ano INT
    )
    -- Este trecho foi fornecido pelo passo-a-passo do lab.
    ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.lazy.LazySimpleSerDe'
    WITH SERDEPROPERTIES (
     'serialization.format' = ',',
     'field.delim' = ','
    )
    -- Caminho no bucket S3 que contém o arquivo nomes.csv
    LOCATION 's3://ferraoexemplo.com/dados/'
```

**5- Primeira consulta**
![](<Evidencias/Lab AWS Athena/6.png>)

**6- Query para obter os 3 nomes mais frequentes, por década, a partir de 1950**
![](<Evidencias/Lab AWS Athena/7.png>)

```SQL
-- CTE que calcula o total de ocorrências por nome em cada década
WITH totais_por_nome AS (
    SELECT
        Nome,
        -- Converte o ano para a respectiva década (1953 -> 1950)
        (Ano / 10) * 10 AS Decada,
        SUM(Total) AS Total
    FROM meubanco.pessoas
    -- Filtrando por Ano >= 1950
    WHERE Ano >= 1950
    -- Agrupa por nome e década
    GROUP BY Nome, (Ano / 10) * 10
),

-- CTE que ranqueia os nomes dentro de cada década
ranked_nomes AS (
    SELECT
        Nome,
        Decada,
        Total,
        -- Atribui um número de ranking dentro de cada década,
        -- ordenando de forma decrescente
        ROW_NUMBER() OVER (PARTITION BY Decada ORDER BY Total DESC) AS rn
    FROM totais_por_nome
)

-- Seleciona os 3 nomes mais frequentes por década
SELECT
    Decada,
    Nome,
    Total
FROM ranked_nomes
-- Filtra apenas os 3 primeiros por década (rn = 1, 2 ou 3)
WHERE rn <= 3
-- Ordena para mostrar por década e dentro dela do maior para o menor
ORDER BY Decada, Total DESC;
```

![](<Evidencias/Lab AWS Athena/8.png>)
*Resultado da query.*

#### Lab AWS Lambda

**1- Criando a função Lambda**
![](<Evidencias/Lab AWS Lambda/1.png>)
*Nomeada como `minhaFuncao`*

**2- Adicionando o código do script**
![](<Evidencias/Lab AWS Lambda/2.png>)

**3- Realizando o deploy**
![](<Evidencias/Lab AWS Lambda/3.png>)

**4- Execução do teste com erro**
![](<Evidencias/Lab AWS Lambda/4.png>)
*Houve um engano nessa etapa, ao colar o código fornecido no lab, não percebi que a identação estava errada. O erro era esperado, mas obtive um erro diferente, posteriormente isso foi corrigido.*

**5- Criação e build da imagem na máquina local**
![](<Evidencias/Lab AWS Lambda/5.png>)

```Dockerfile
FROM amazonlinux:2023
RUN yum update -y
RUN yum install -y \
    python3-pip \
    zip
RUN yum -y clean all
```

**6- Criação do diretório `layer_dir/python` dentro do container**
![](<Evidencias/Lab AWS Lambda/6.png>)

**7- Instalando as dependências no container**
![](<Evidencias/Lab AWS Lambda/7.png>)

![](<Evidencias/Lab AWS Lambda/8.png>)

**8- Exportando o zip da pasta do container**
![](<Evidencias/Lab AWS Lambda/9.png>)

**9- Adicionando o zip ao bucket**
![](<Evidencias/Lab AWS Lambda/10.png>)
*Não me preocupei muito com a organização, mas poderia criar uma pasta para esses arquivos de layers.*

**10- Camada "PandasLayer" adicionada à função**
![](<Evidencias/Lab AWS Lambda/11.png>)

**11- Alterando as configurações do ambiente de execução**
![](<Evidencias/Lab AWS Lambda/12.png>)
*Aumentei a memória de 128MB para 256MB, e o tempo limite de execução de 15 segundos para 50 segundos.*

**12- Teste executado com sucesso**
![](<Evidencias/Lab AWS Lambda/13.png>)

**13- Arquivos que foram criados localmente (registrando pois irei remover o zip)**
![](<Evidencias/Lab AWS Lambda/14.png>)

</details>


## :mortar_board: Certificados
![](Certificados/aws-partner-sales-accreditation.png)
[Link para verificação](https://www.credly.com/badges/092d8bc6-b224-439e-a96a-42964d916605/public_url)

<br>

![](Certificados/aws-partner-cloud-economics-essentials.png)
[Link para verificação](https://www.credly.com/badges/7fa10ebd-6d2d-41a1-ad1d-55172810391d/public_url)

<br>

![](Certificados/aws-partner-cloud-economics-essentials.png)
[Link para verificação](https://www.credly.com/badges/206bc2c3-caff-46ed-8b4a-bd2c60777722/public_url)


<p align="center"> <sub>Feito por Rafael Ferrão • Atualizado em 09/09/2025</sub> </p>