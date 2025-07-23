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