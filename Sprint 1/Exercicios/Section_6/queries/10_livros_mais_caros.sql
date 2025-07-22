SELECT 
    l.cod AS CodLivro, 
    l.titulo AS Titulo, 
    l.autor AS CodAutor, 
    a.nome AS NomeAutor, 
    l.valor AS Valor, 
    l.editora AS CodEditora, 
    e.nome AS NomeEditora
FROM
    livro AS l
    LEFT JOIN autor AS a ON l.autor = a.codAutor
    LEFT JOIN editora AS e ON l.editora = e.codEditora
ORDER BY valor DESC
LIMIT 10;