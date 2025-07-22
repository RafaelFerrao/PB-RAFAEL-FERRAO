-- Ex07
--Apresente a query para listar o nome dos autores com nenhuma publicação. Apresentá-los em ordem crescente.

SELECT a.nome
FROM autor AS a
    LEFT JOIN livro AS l ON a.codautor = l.autor
GROUP BY
    a.codautor
HAVING
    count(l.cod) = 0
ORDER BY a.nome ASC;