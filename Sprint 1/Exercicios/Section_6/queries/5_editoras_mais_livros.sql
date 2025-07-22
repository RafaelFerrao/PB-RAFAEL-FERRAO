SELECT
    e.codEditora AS CodEditora,
    e.nome AS NomeEditora,
    COUNT(l.cod) AS QuantidadeLivros
FROM livro AS l
LEFT JOIN editora AS e
    ON e.codEditora = l.editora
GROUP BY e.codEditora
ORDER BY QuantidadeLivros DESC
LIMIT 5;