INSERT INTO tb_pais (nomePais)
SELECT DISTINCT paisCliente
FROM tb_locacao_old;

INSERT INTO tb_estado (nomeEstado, idPais)
SELECT DISTINCT l.estadoCliente, p.idPais
FROM tb_locacao_old l
JOIN tb_pais p ON p.nomePais = l.paisCliente;

INSERT INTO tb_cidade (nomeCidade, idEstado)
SELECT DISTINCT l.cidadeCliente, e.idEstado
FROM tb_locacao_old l
JOIN tb_estado e ON e.nomeEstado = l.estadoCliente;

INSERT INTO tb_cliente (idCliente, nomeCliente, idCidade)
SELECT DISTINCT 
    l.idCliente,
    l.nomeCliente,
    c.idCidade
FROM tb_locacao_old l
JOIN tb_cidade c ON c.nomeCidade = l.cidadeCliente
JOIN tb_estado e ON e.idEstado = c.idEstado
JOIN tb_pais p ON p.idPais = e.idPais
WHERE c.nomeCidade = l.cidadeCliente 
  AND e.nomeEstado = l.estadoCliente 
  AND p.nomePais = l.paisCliente;

INSERT INTO tb_combustivel (idCombustivel, tipoCombustivel)
SELECT DISTINCT idCombustivel, tipoCombustivel
FROM tb_locacao_old;

INSERT INTO tb_carro (idCarro, kmCarro, chassiCarro, marcaCarro, modeloCarro, anoCarro)
SELECT idCarro, MAX(kmCarro), chassiCarro, marcaCarro, modeloCarro, anoCarro
FROM tb_locacao_old
GROUP BY idCarro, chassiCarro, marcaCarro, modeloCarro, anoCarro;

INSERT INTO tb_carro_combustivel (idCarro, idCombustivel)
SELECT DISTINCT idCarro, idCombustivel
FROM tb_locacao_old;

INSERT INTO tb_vendedor (idVendedor, nomeVendedor, sexoVendedor, idEstado)
SELECT DISTINCT 
    l.idVendedor,
    l.nomeVendedor,
    l.sexoVendedor,
    e.idEstado
FROM tb_locacao_old l
JOIN tb_estado e ON e.nomeEstado = l.estadoVendedor;

INSERT INTO tb_locacao (
    idLocacao, idCliente, idCarro, idVendedor,
    dataLocacao, horaLocacao, qtdDiaria, vlrDiaria,
    dataEntrega, horaEntrega
)
SELECT
    idLocacao, idCliente, idCarro, idVendedor,
    dataLocacao, horaLocacao, qtdDiaria, vlrDiaria,
    dataEntrega, horaEntrega
FROM tb_locacao_old;
