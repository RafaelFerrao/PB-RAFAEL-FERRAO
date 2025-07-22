-- Ex12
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


