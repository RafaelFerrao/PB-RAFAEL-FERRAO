DROP VIEW IF EXISTS fato_locacao;
DROP VIEW IF EXISTS dim_cliente;
DROP VIEW IF EXISTS dim_combustivel;
DROP VIEW IF EXISTS dim_carro;
DROP VIEW IF EXISTS dim_carro_combustivel;
DROP VIEW IF EXISTS dim_vendedor;
DROP VIEW IF EXISTS dim_data;


CREATE VIEW fato_locacao AS
SELECT
    idLocacao AS codigo,
    idCliente AS cliente,
    idCarro AS carro,
    idVendedor AS vendedor,
    printf('%04d-%02d-%02d', dataLocacao / 10000, (dataLocacao / 100) % 100, dataLocacao % 100) AS dataLocacao,
    horaLocacao,
    printf('%04d-%02d-%02d', dataEntrega / 10000, (dataEntrega / 100) % 100, dataEntrega % 100) AS dataEntrega,
    horaEntrega,
    qtdDiaria AS quantidadeDiaria,
    vlrDiaria AS valorDiaria
FROM tb_locacao;

CREATE VIEW dim_cliente AS
SELECT
    idCliente AS codigo,
    nomeCliente AS nome,
    c.idCidade AS codigoCidade,
    c.nomeCidade AS cidade,
    e.idEstado AS codigoEstado,
    e.nomeEstado AS estado,
    CASE
        WHEN e.nomeEstado IN ('Paraná', 'Santa Catarina', 'Rio Grande do Sul') THEN 'sul'
        WHEN e.nomeEstado IN ('São Paulo', 'Rio de Janeiro', 'Minas Gerais', 'Espírito Santo') THEN 'sudeste'
        WHEN e.nomeEstado IN ('Goiás', 'Mato Grosso', 'Mato Grosso do Sul', 'Distrito Federal') THEN 'centroOeste'
        WHEN e.nomeEstado IN ('Bahia', 'Sergipe', 'Alagoas', 'Pernambuco', 'Paraíba', 'Rio Grande do Norte', 'Ceará', 'Piauí', 'Maranhão') THEN 'nordeste'
        WHEN e.nomeEstado IN ('Acre', 'Amazonas', 'Roraima', 'Rondônia', 'Pará', 'Amapá', 'Tocantins') THEN 'norte'
        ELSE 'NA'
    END AS regiao,
    p.idPais AS codigoPais,
    p.nomePais AS pais
FROM tb_cliente cl
JOIN tb_cidade c ON cl.idCidade = c.idCidade
JOIN tb_estado e ON c.idEstado = e.idEstado
JOIN tb_pais p ON e.idPais = p.idPais;

CREATE VIEW dim_combustivel AS
SELECT
    idCombustivel AS codigo,
    tipoCombustivel AS tipo
FROM tb_combustivel;

-- CREATE VIEW dim_localidade AS
-- SELECT
--     c.idCidade AS codigoCidade,
--     e.idEstado AS codigoEstado,
--     p.idPais AS codigoPais,
--     c.nomeCidade AS cidade,
--     e.nomeEstado AS estado,
--     p.nomePais AS pais,
-- FROM tb_cidade c
-- JOIN tb_estado e ON c.idEstado = e.idEstado
-- JOIN tb_pais p ON e.idPais = p.idPais;

CREATE VIEW dim_carro AS
SELECT
    idCarro AS codigo,
    kmCarro AS kmRodados,
    chassiCarro AS chassi,
    marcaCarro AS marca,
    modeloCarro AS modelo,
    anoCarro AS ano
FROM tb_carro;

CREATE VIEW dim_carro_combustivel AS
SELECT
    idCarro AS codigoCarro,
    idCombustivel AS codigoCombustivel
FROM tb_carro_combustivel;

CREATE VIEW dim_vendedor AS
SELECT
    v.idVendedor AS codigo,
    v.nomeVendedor AS nome,
    CASE sexoVendedor
        WHEN 0 THEN 'masculino'
        WHEN 1 THEN 'feminino'
        ELSE 'outro'
    END AS sexo,
    v.idEstado AS codigoEstado,
    e.nomeEstado AS estadoNome,
    CASE
        WHEN e.nomeEstado IN ('Paraná', 'Santa Catarina', 'Rio Grande do Sul') THEN 'sul'
        WHEN e.nomeEstado IN ('São Paulo', 'Rio de Janeiro', 'Minas Gerais', 'Espírito Santo') THEN 'sudeste'
        WHEN e.nomeEstado IN ('Goiás', 'Mato Grosso', 'Mato Grosso do Sul', 'Distrito Federal') THEN 'centroOeste'
        WHEN e.nomeEstado IN ('Bahia', 'Sergipe', 'Alagoas', 'Pernambuco', 'Paraíba', 'Rio Grande do Norte', 'Ceará', 'Piauí', 'Maranhão') THEN 'nordeste'
        WHEN e.nomeEstado IN ('Acre', 'Amazonas', 'Roraima', 'Rondônia', 'Pará', 'Amapá', 'Tocantins') THEN 'norte'
        ELSE 'NA' --n se aplica
    END AS regiao
FROM tb_vendedor v
JOIN tb_estado e ON v.idEstado = e.idEstado;

CREATE VIEW dim_data AS
SELECT DISTINCT
    printf('%04d-%02d-%02d', dataInt / 10000, (dataInt / 100) % 100, dataInt % 100) AS dataCompleta,
    dataInt / 10000 AS ano,
    (dataInt / 100) % 100 AS mes,
    dataInt % 100 AS dia,
    CASE strftime('%w', printf('%04d-%02d-%02d', dataInt / 10000, (dataInt / 100) % 100, dataInt % 100))
        WHEN '0' THEN 'domingo'
        WHEN '1' THEN 'segunda-feira'
        WHEN '2' THEN 'terca-feira'
        WHEN '3' THEN 'quarta-feira'
        WHEN '4' THEN 'quinta-feira'
        WHEN '5' THEN 'sexta-feira'
        WHEN '6' THEN 'sabado'
    END AS diaSemana
FROM (
    SELECT dataLocacao AS dataInt FROM tb_locacao
    UNION
    SELECT dataEntrega AS dataInt FROM tb_locacao
);
