-- Ex06
--Apresente a query para listar o autor com maior número de livros publicados.
--O resultado deve conter apenas as colunas codautor, nome, quantidade_publicacoes.

SELECT a.codautor, a.nome, count(l.cod) AS quantidade_publicacoes
FROM autor AS a
    LEFT JOIN livro AS l ON a.codautor = l.autor
GROUP BY
    a.codautor
ORDER BY quantidade_publicacoes DESC
LIMIT 1;