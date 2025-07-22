-- Apresente a query para listar todos os livros publicados após 2014. Ordenar pela coluna cod, em ordem crescente, as linhas.
SELECT *
FROM livro
WHERE
    publicacao > '2014-12-31'
ORDER BY cod ASC;