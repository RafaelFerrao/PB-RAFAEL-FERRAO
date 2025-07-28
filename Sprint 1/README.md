<h1 align="center">Sprint 1 :rocket:</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Em%20Progresso-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-SQL%20%7C%20Git%20%7C%20Markdown-blue?style=for-the-badge"/>
</p>

---

## :dart: Desafio

> **Sobre esta seção:** \
> Aqui detalho, através de um README, a resolução do desafio desenvolvido na sprint.

- [Desafio: Modelagem de Dados Relacional e Dimensional com Linguagem SQL](Desafio/README.md)

## :seedling: Aprendizados

> **Sobre esta seção:** \
> Aqui compartilho os **principais** conceitos e ferramentas que revisei ou aprendi durante a realização dos cursos listados na plataforma AI/R Learning.

<details>
<summary><strong>:octocat: Git e GitHub</strong> :white_check_mark:</summary>

Já conhecia o **Git** e o **GitHub**, pois os utilizo com frequência, mas nem sempre de forma tão organizada.  
Recentemente, estudei sobre os **_Conventional Commits_** (baseado principalmente nos guidelines do angular) para os commits.  
Agora, estou tentando aplicar uma estrutura mais organizada aos commits neste repositório. Também encontrei este [site](https://gist.github.com/rxaviers/7360908) com vários emojis que o github reconhece, muito útil pra deixar meus readme's mais criativos.

</details>

<br>

<details>
<summary><strong>:pencil: Markdown</strong> :white_check_mark:</summary>

Tenho bastante contato com **Markdown** porque uso o **Obsidian** diariamente para organizar minhas anotações. Inicialmente tentei fazer o meu readme de apresentação utilizando um pouco de CSS, pois por vezes o Notion e o Obsidian conseguem reconhecer, mas com o Github não funcionou, então precisei reverter. Então meus readme contêm um pouco de **HTML** (que me permite editar algumas propriedades básicas, como tamanho de uma imagem) e Markdown.  
No entanto, explorei alguns recursos adicionais que o GitHub oferece:
- Linkar **issues**, **pull requests** e **usuários**.

</details>

<br>


<details>
<summary><strong>:bar_chart: SQL para Análise de Dados: Do Básico ao Avançado</strong> :white_check_mark:</summary>

Revisei os principais conceitos de SQL com exercícios práticos:
- `SELECT`, `WHERE`, `LIMIT`, `ORDER BY`, `DISTINCT`.
- **Agregações**.
- **Joins**.
- Inserções, `UPDATE` e `DELETE`.

Também estou me aprofundando em tópicos que usava pouco, como:
- `UNION`.
- **Subqueries**.
- **Tratamento de dados** com funções SQL.

</details>

<br>


## :brain: Exercícios

> **Sobre esta seção:**\
> Aqui eu discorro acerca dos exercícios que realizei durante os cursos, apresentando as evidências e o link para os códigos desenvolvidos. A depender do exercício, haverá uma explicação mais detalhada do que foi feito.

<details>
<summary><h3>:open_file_folder: Seção 3: Linguagem SQL - Caso de Estudo "Biblioteca"</h3></summary>

#### **Resumo**
Os exercícios da Seção 3 focam em **queries SQL** ao banco de dados de uma biblioteca fictícia. Abaixo está o **Diagrama Entidade-Relacionamento** utilizado como base para os exercícios.

<img src="Exercicios/Section_3/der_biblioteca.png" width="500"/>

#### **Exercícios**

1. [ex1.sql](Exercicios/Section_3/ex1.sql)

   ```sql
    -- Apresente a query para listar todos os livros publicados após 2014. Ordenar pela coluna cod, em ordem crescente, as linhas.
    SELECT *
    FROM livro
    WHERE
        publicacao > '2014-12-31'
    ORDER BY cod ASC;
   ```

   Este exercício é bem simples, apenas filtrei os livros publicados após 2014 (utilizando a última data do ano) e ordenei pelo código do livro. 

2. [ex2.sql](Exercicios/Section_3/ex2.sql)

   ```sql
    -- Apresente a query para listar os 10 livros mais caros.
    -- Ordenar as linhas pela coluna valor, em ordem decrescente Atenção às colunas esperadas no resultado final: titulo, valor.

    SELECT titulo, valor FROM livro ORDER BY valor DESC LIMIT 10;
   ```

    Neste exercício, utilizei o `ORDER BY` para ordenar os livros pelo valor em ordem decrescente, garantindo que os valores mais altos estariam no começo. Assim, apenas aplico o `LIMIT` para retornar apenas os 10 livros mais caros.

3. [ex3.sql](Exercicios/Section_3/ex3.sql)

    ```sql
      --Apresente a query para listar as 5 editoras com mais livros na biblioteca.
      --O resultado deve conter apenas as colunas quantidade, nome, estado e cidade.
      --Ordenar as linhas pela coluna que representa a quantidade de livros em ordem decrescente.

      SELECT
          COUNT(*) AS quantidade,
          e.nome,
          end.estado,
          end.cidade
      FROM
          livro AS l
      LEFT JOIN
          editora AS e
          ON e.codEditora = l.editora
      LEFT JOIN
          endereco AS end
          ON e.endereco = end.codEndereco
      GROUP BY
          e.nome, end.estado, end.cidade
      ORDER BY
          quantidade DESC
      LIMIT 5;
    ```

    Neste exercício, utilizei `LEFT JOIN` para unir as tabelas `livro`, `editora` e `endereco`, garantindo que todas as editoras fossem consideradas, mesmo aquelas sem livros. Em seguida, apliquei `COUNT(*)` para contar os livros por editora e agrupei os resultados. Por fim, ordenei os resultados pela quantidade de livros e limitei a 5 editoras (embora o retorno contenha apenas 2 editoras). 
    
    *Neste exercício tive um pequeno problema, pois inicialmente ao inverter a ordem do LEFT JOIN para EDITORA -> LIVRO, o resultado mudava. O monitor Flávio foi quem conseguiu identificar o erro.*
  

4. [ex4.sql](Exercicios/Section_3/ex4.sql)

   ```sql
    --Apresente a query para listar a quantidade de livros publicada por cada autor. Ordenar as linhas pela coluna nome (autor), em ordem crescente.
    --Além desta, apresentar as colunas codautor, nascimento e quantidade (total de livros de sua autoria).

    --Dica para ordenação: Utilize Replace

    SELECT a.nome, a.codautor, a.nascimento, count(l.cod) AS quantidade
    FROM autor AS a
        LEFT JOIN livro AS l ON a.codautor = l.autor
    GROUP BY
        a.nome, a.codautor, a.nascimento
    ORDER BY replace(upper(a.nome), 'Á', 'A') ASC;
   ```

    Neste exercício, utilizei `LEFT JOIN` para unir as tabelas `autor` e `livro`, garantindo que todos os autores fossem considerados, mesmo aqueles sem livros. Em seguida, apliquei `COUNT(l.cod)` para contar os livros por autor e agrupei os resultados.

    Este exercício também teve um pequeno contratempo. Tal qual a dica já indicava, o replace deveria ser utilizado para garantir a ordenação da consulta. Uma vez que um dos autores retornados possuía um acento na sua inicial (Ávila). Uma vez identificado que isso era uma ocorrência pontual (e que remover todos os acentos é uma query mais complexa), utilizei o `REPLACE` para substituir o acento por uma letra sem acento, garantindo que a ordenação fosse feita corretamente.


5. [ex5.sql](Exercicios/Section_3/ex5.sql)

   ```sql
    --Apresente a query para listar o nome dos autores que publicaram livros através de editoras NÃO situadas na região sul do Brasil.
    --Ordene o resultado pela coluna nome, em ordem crescente. Não podem haver nomes repetidos em seu retorno.

    SELECT DISTINCT a.nome FROM autor AS a
    LEFT JOIN livro AS l ON a.codAutor = l.autor 
    LEFT JOIN editora AS e ON l.editora = e.codEditora
    LEFT JOIN endereco AS end on e.endereco = end.codendereco
    WHERE upper(end.estado) NOT IN ("RIO GRANDE DO SUL", "PARANÁ", "SANTA CATARINA")
   ```
    Aqui temos todas as tabelas do banco de dados envolvidas. Como queremos o nome dos autores, parti da tabela `autor` e fui "joinando" as demais tabelas. Ao atingir a tabela de endereço, é aplicado o filtro na região do estado (utilizando um `NOT IN`), o `upper` para ajuda a garantir que a comparação fosse feita corretamente, independentemente de como o estado estivesse escrito. Por fim, utilizei o `DISTINCT` para garantir que não houvesse nomes repetidos no resultado (Ex: aparecer 2x o nome de alguém que publicou através de duas editoras diferentes, cada uma em um estado).


6. [ex6.sql](Exercicios/Section_3/ex6.sql)

   ```sql
    --Apresente a query para listar o autor com maior número de livros publicados.
    --O resultado deve conter apenas as colunas codautor, nome, quantidade_publicacoes.

    SELECT a.codautor, a.nome, count(l.cod) AS quantidade_publicacoes
    FROM autor AS a
        LEFT JOIN livro AS l ON a.codautor = l.autor
    GROUP BY
        a.codautor
    ORDER BY quantidade_publicacoes DESC
    LIMIT 1;
   ```
    Fiz um `SELECT` do código e nome do autor e um `LEFT JOIN` com a tabela de livros através do código do autor. Utilizo o `COUNT(l.cod)` para contar o número de publicações de cada autor, agrupando pelo código do autor. Com o `ORDER BY` pela quantidade de publicações, em ordem decrescente, e `LIMIT 1` obtenho apenas o autor com o maior número de publicações.


7. [ex7.sql](Exercicios/Section_3/ex7.sql)

   ```sql
    --Apresente a query para listar o nome dos autores com nenhuma publicação. Apresentá-los em ordem crescente.

    SELECT a.nome
    FROM autor AS a
        LEFT JOIN livro AS l ON a.codautor = l.autor
    GROUP BY
        a.codautor
    HAVING
        count(l.cod) = 0
    ORDER BY a.nome ASC;
   ```
    Realizo a contagem de livros por autor, utilizando o `LEFT JOIN` entre as tabelas `autor` e `livro`. Em seguida, agrupo os resultados pelo código do autor e utilizo o `HAVING` para filtrar aqueles com contagem de livros igual a zero. Por fim, ordeno os resultados pelo nome do autor em ordem crescente.

</details>

<details>
<summary><h3>:open_file_folder: Seção 4: Linguagem SQL - Caso de Estudo "Loja"</h3></summary>

#### **Resumo**
Esta seção, de forma similar a anterior, foca em queries **SQL** a um banco de dados. Neste cenário, é utilizado o banco de dados de uma loja, que mantêm um funil de vendas, coletando alguns dados sobre os acessos. Abaixo está o **Diagrama Entidade-Relacionamento** utilizado como base para os exercícios.

<img src="Exercicios/Section_4/der_loja.png" width="500"/>

#### **Exercícios**

8. [ex8.sql](Exercicios/Section_4/ex8.sql)

   ```sql
    --Apresente a query para listar o código e o nome do vendedor com maior número de vendas (contagem), e que estas vendas estejam com o status concluída.
    --As colunas presentes no resultado devem ser, portanto, cdvdd e nmvdd.

    SELECT vendedor.cdvdd, vendedor.nmvdd
    FROM
        tbvendedor as vendedor
        LEFT JOIN tbvendas AS vendas ON vendas.cdvdd = vendedor.cdvdd
    WHERE
        vendas.status = 'Concluído'
    GROUP BY
        vendedor.cdvdd
    ORDER BY count(cdven) DESC
    LIMIT 1
   ```
    As vendas estão registradas na tabela `tbvendas`, e o vendedor na tabela `tbvendedor`. Uso um `LEFT JOIN` entre as duas tabelas e pelo status "Concluído". Em seguida, agrupei os resultados pelo código do vendedor e ordenei pela contagem de vendas em ordem decrescente. Utilizando o `LIMIT 1` retorno apenas o vendedor com o maior número de vendas concluídas.


9. [ex9.sql](Exercicios/Section_4/ex9.sql)

   ```sql
    --Apresente a query para listar o código e nome do produto mais vendido entre as datas de 2014-02-03 até 2018-02-02, e que estas vendas estejam com o status concluída.
    --As colunas presentes no resultado devem ser cdpro e nmpro.

    SELECT cdpro, nmpro
    FROM tbvendas
    WHERE
        status = 'Concluído'
        AND dtven BETWEEN '2014-02-03' AND '2018-02-02'
    GROUP BY
        cdpro
    ORDER BY count(cdven) DESC
    LIMIT 1
   ```
    Busco o código e o nome do produto na tabela `tbvendas`, depois filtro pelo status "Concluído" e pelas datas especificadas. Agrupa os resultados pelo código do produto, e ordena pela contagem de vendas em ordem decrescente, realizando a contagem de quantas vezes cada cdpro está presente na tabela. Por fim, utilizo o `LIMIT 1` para retornar apenas o produto mais vendido nesse período.


10. [ex10.sql](Exercicios/Section_4/ex10.sql)

    ```sql
    --A comissão de um vendedor é definida a partir de um percentual sobre o total de vendas (quantidade * valor unitário) por ele realizado.
    --O percentual de comissão de cada vendedor está armazenado na coluna perccomissao, tabela tbvendedor.

    --Com base em tais informações, calcule a comissão de todos os vendedores, considerando todas as vendas armazenadas na base de dados com status concluído.

    --As colunas presentes no resultado devem ser vendedor, valor_total_vendas e comissao.
    --O valor de comissão deve ser apresentado em ordem decrescente arredondado na segunda casa decimal.

    SELECT
        v.nmvdd AS vendedor,
        SUM(ve.qtd * ve.vrunt) AS valor_total_vendas,
        ROUND(SUM(ve.qtd * ve.vrunt) * v.perccomissao / 100,2) AS comissao
    FROM tbvendedor AS v
        INNER JOIN tbvendas AS ve ON v.cdvdd = ve.cdvdd
    WHERE
        ve.status = 'Concluído'
    GROUP BY
        v.cdvdd
    ORDER BY comissao DESC;
    ```
    Primeiro, precisamos calcular o quanto cada vendedor vendeu. Dessa forma, pode-se realizar um `SUM` do produto da quantidade vendida (`qtd`) pelo valor unitário (`vrunt`), agrupando pelo código do vendedor. Em seguida, multiplica-se pelo percentual de comissão do vendedor (`perccomissao`) e divide por 100 para obter o valor em reais. Por fim, arredondamos o resultado para duas casas decimais com `ROUND`.


11. [ex11.sql](Exercicios/Section_4/ex11.sql)

    ```sql
    --Apresente a query para listar o código e nome cliente com maior gasto na loja. 
    --As colunas presentes no resultado devem ser cdcli, nmcli e gasto, esta última representando o somatório das vendas (concluídas) atribuídas ao cliente.

    SELECT cdcli, nmcli, SUM(qtd * vrunt) AS gasto FROM tbvendas
    WHERE status = 'Concluído'
    GROUP BY cdcli
    ORDER BY gasto DESC
    LIMIT 1
    ```
    De maneira similar ao exercício anterior, calculamos o gasto total, dessa vez por cada cliente, multiplicando a quantidade comprada (`qtd`) pelo valor unitário (`vrunt`). Agrupamos os resultados pelo código do cliente (`cdcli`) e ordenamos pelo total gasto em ordem decrescente. Com o `LIMIT 1` retornamos apenas o cliente com o maior gasto.


12. [ex12.sql](Exercicios/Section_4/ex12.sql)

    ```sql
    --Apresente a query para listar código, nome e data de nascimento dos dependentes do vendedor com menor valor total bruto em vendas (não sendo zero). 
    --As colunas presentes no resultado devem ser cddep, nmdep, dtnasc e valor_total_vendas.

    WITH menor_venda_cte AS (
        SELECT v.cdvdd, SUM(ve.vrunt * ve.qtd) AS valor_total_vendas
        FROM tbvendedor AS v
        LEFT JOIN tbvendas AS ve USING (cdvdd)
        WHERE ve.status = 'Concluído'
        GROUP BY v.cdvdd
        HAVING SUM(ve.vrunt * ve.qtd) > 0
        ORDER BY valor_total_vendas ASC
        LIMIT 1
    )
    SELECT d.cddep, d.nmdep, d.dtnasc, cmv.valor_total_vendas FROM tbdependente AS d
    INNER JOIN menor_venda_cte AS cmv ON d.cdvdd = cmv.cdvdd
    ORDER BY d.cddep;
    ```

    Este foi um pouco mais desafiador, porque tudo me levou a crer que era super importante utilizar uma subquery para encontrar o vendedor com o menor valor total bruto em vendas. Primeiro, criei uma CTE (`menor_venda_cte`) que calcula o total de vendas por vendedor, filtrando pelo status "Concluído" e garantindo que o total seja maior que zero. Em seguida, ordenei os resultados pelo valor total de vendas em ordem ascendente e limitei a 1 para obter o vendedor com o menor valor total.

    Uma vez com o código do vendedor em mãos, realiza-se o `INNER JOIN` com a tabela de dependentes (`tbdependente`) para obter os dados dos dependentes do vendedor. Por fim, ordeno os resultados pelo código do dependente (`cddep`).


13. [ex13.sql](Exercicios/Section_4/ex13.sql)

    ```sql
    --Apresente a query para listar os 10 produtos menos vendidos pelos canais de E-Commerce ou Matriz (Considerar apenas vendas concluídas).  
    --As colunas presentes no resultado devem ser cdpro, nmcanalvendas, nmpro e quantidade_vendas.

    SELECT cdpro, nmcanalvendas, nmpro, SUM(qtd) AS quantidade_vendas FROM tbvendas
    WHERE status = 'Concluído' AND nmcanalvendas IN ('Matriz', 'Ecommerce')
    GROUP BY cdpro, nmcanalvendas, nmpro
    ORDER BY quantidade_vendas ASC
    LIMIT 10
    ```

    Aqui eu realizo essa busca com um `SUM(qtd)` para contar a quantidade de vendas de cada produto, já que o valor de vendas não importa, mas sim sua quantidade. Utilizo o `WHERE` para filtrar pelo status "Concluído" e utilizon o `IN` para filtrar pelos canais de vendas "Matriz" e "Ecommerce". Agrupo os resultados pelo código do produto (`cdpro`), nome do canal de vendas (`nmcanalvendas`) e nome do produto (`nmpro`). Por fim, ordeno os resultados pela quantidade de vendas em ordem ascendente e limito a 10 produtos. Havia utilizado o tratamento de dados com replace, mas percebi que o resultado na udemy estava correto mesmo sem o tratamento, então removi.


14. [ex14.sql](Exercicios/Section_4/ex14.sql)

    ```sql
    --Apresente a query para listar o gasto médio por estado da federação. As colunas presentes no resultado devem ser estado e gastomedio. 
    --Considere apresentar a coluna gastomedio arredondada na segunda casa decimal e ordenado de forma decrescente.
    --Observação: Apenas vendas com status concluído.

    SELECT estado, ROUND(AVG(qtd * vrunt), 2) as gastomedio FROM tbvendas
    WHERE status = 'Concluído'
    GROUP BY estado
    ORDER BY gastomedio DESC
    ```

    Neste exercício, calculo o gasto médio por estado da federação, multiplicando a quantidade comprada (`qtd`) pelo valor unitário (`vrunt`). Utilizo o `AVG` para calcular a média e o `ROUND` para arredondar o resultado para duas casas decimais. Agrupo os resultados pelo estado e ordeno pela média de gastos em ordem decrescente.


15. [ex15.sql](Exercicios/Section_4/ex15.sql)

    ```sql
    --Apresente a query para listar os códigos das vendas identificadas como deletadas. Apresente o resultado em ordem crescente.

    SELECT cdven FROM tbvendas
    WHERE deletado = 1
    ORDER BY cdven ASC
    ```

    Essa é bem simples, basta selecionar o código das vendas filtrando com o `WHERE` para aquelas que foram deletadas (`deletado = 1`). Por fim, ordeno os resultados pelo código da venda em ordem crescente.


16. [ex16.sql](Exercicios/Section_4/ex16.sql)

    ```sql
    --Apresente a query para listar a quantidade média vendida de cada produto agrupado por estado da federação. 
    --As colunas presentes no resultado devem ser estado e nmprod e quantidade_media. Considere arredondar o valor da coluna quantidade_media na quarta casa decimal. 
    --Ordene os resultados pelo estado (1º) e nome do produto (2º).

    SELECT estado, nmpro, ROUND(AVG(qtd), 4) AS quantidade_media FROM tbvendas
    WHERE status = 'Concluído'
    GROUP BY estado, nmpro
    ORDER BY estado, nmpro
    ```

    Neste exercício, calculo a quantidade média de cada produto vendido por estado. No retorno da consulta assim têm-se o estado (`estado`), o nome do produto (`nmpro`), que realizam o agrupamento, e a quantidade média arredondada para quatro casas decimais (`ROUND(AVG(qtd), 4)`). Mais uma vez, o valor das vendas não importa, e sim o número de vendas.

</details>


<details>
<summary><h3>:open_file_folder: Seção 6: Linguagem SQL - Exportação de Dados</h3></summary>

#### **Resumo**
Neste exercício, devemos exportar os dados do retorno de duas queries para um arquivo CSV. Para isso, utilizamos o arquivo `.sqlite` do exercício da biblioteca. O exercício deixa em aberto como fazer isso, mas eu o fiz utilizando um script Python que utiliza a biblioteca `sqlite3` para conectar ao banco de dados e a biblioteca `csv` para escrever os dados em um arquivo CSV. Também fiz com que essa solução fosse parametrizável, permitindo que o usuário resolva os dois exercícios.

#### **Resolução**


##### Explicação do Script
O script [`sql_to_csv.py`](Exercicios/Section_6/sql_to_csv.py) permite que o usuário informe alguns parâmetros. 

Primeiro, o usuário pode informar utilizar o `--db` para informar o caminho do banco de dados SQLite. Se não for informado, o script assume que o arquivo `.sqlite` está [nesta pasta](Exercicios/db_sqlite/biblioteca.sqlite), e assume que o interpretador do python está sendo executado a partir do diretório `Exercicios/Section_6`.


Em seguida, o usuário pode informar a query a ser executada com `--sql`, e o caminho do arquivo `.sql` com a consulta a ser executada. As queries utilizadas para resolver os exercícios estão disponíveis na pasta [`Exercicios/Section_6/queries`](Exercicios/Section_6/queries).

O usuário pode também informar o caminho de um arquivo `.txt` contendo os cabeçalhos das colunas com o `--cols`. O arquivo deve estar ordenado, de tal forma que em cada linha, há o nome do cabeçalho desejado, separados apenas pelas quebras de linhas. Se não for especificado, o script assume que o cabeçalho será o mesmo da query. 

Com o `--sep` é possível informar o separador a ser utilizado no arquivo CSV. O padrão é `;`, mas pode ser alterado para `,`, `|` ou outro separador.

E, por fim, o usuário pode informar o caminho do arquivo CSV a ser gerado com `--out`. Se não for especificado, o script assume que o arquivo será salvo na mesma pasta do script, com o nome `output.csv`.

##### Resolvendo os Exercícios

1. *Exportar o resultado da query que obtêm os 10 livros mais caros para um arquivo CSV utilizando o `;` como separador. Essa query deve respeitar o nome das colunas no cabeçalho do retorno (`CodLivro`, `Titulo`, `CodAutor`, `NomeAutor`, `Valor`, `CodEditora`, `NomeEditora`).*

    Para resolver esse exercício, pode-se executar o seguinte comando no terminal, no diretório onde está o arquivo `sql_to_csv.py`:

    ```bash
    python3 sql_to_csv.py --sql "queries/10_livros_mais_caros.sql" --sep ";" --out "output/output_livros_mais_caros.csv"
    ```

    O resultado desta query se encontra no arquivo [`output_livros_mais_caros.csv`](Exercicios/Section_6/output/output_livros_mais_caros.csv).

    <img src="Evidencias/Section_6/exec1.svg" width="500"/>


2. *Exportar o resultado da query que obtêm as 5 editoras com maior quantidade de livros. Usar o pipe `|` como separador. Respeitar os nomes de cabeçalho (`CodEditora`, `NomeEditora`, `QuantidadeLivros`)*

    Para resolver esse exercício, pode-se executar o seguinte comando no terminal, no diretório onde está o arquivo `sql_to_csv.py`:

    ```bash
    python3 sql_to_csv.py --sql "queries/5_editoras_mais_livros.sql" --sep "|" --out "output/output_editoras_mais_livros.csv"
    ```

    O resultado desta query se encontra no arquivo [`output_editoras_mais_livros.csv`](Exercicios/Section_6/output/utput_editoras_mais_livros.csv).

    <img src="Evidencias/Section_6/exec2.svg" width="500"/>

</details>


## :mortar_board: Certificados

![Certificado Curso GIT](Certificados/certificado_git.jpg)
![Certificado Curso SQL](Certificados/certificado_sql.jpg)



<p align="center"> <sub>Feito por Rafael Ferrão • Atualizado em 23/07/2025</sub> </p>