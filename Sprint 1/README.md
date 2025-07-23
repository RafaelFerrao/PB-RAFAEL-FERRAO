<h1 align="center">Sprint 1 :rocket:</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Status-Em%20Progresso-brightgreen?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Conteúdo-SQL%20%7C%20Git%20%7C%20Markdown-blue?style=for-the-badge"/>
</p>

---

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

<img src="Exercicios/Section_3/DER%20-%20Biblioteca.png" width="500"/>

<summary><strong>Exercícios</strong></summary>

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

</details>


---


## :mortar_board: Certificados

![Certificado Curso GIT](Certificados/certificado_git.jpg)
![Certificado Curso SQL](Certificados/certificado_sql.jpg)



<p align="center"> <sub>Feito por Rafael Ferrão • Atualizado em 23/07/2025</sub> </p>