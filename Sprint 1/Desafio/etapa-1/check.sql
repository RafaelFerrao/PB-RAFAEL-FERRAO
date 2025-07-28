-- Check locacoes
SELECT COUNT(*) AS total_locacao_old FROM tb_locacao_old;
SELECT COUNT(*) AS total_locacao FROM tb_locacao;

-- Check clientes
SELECT COUNT(DISTINCT idCliente) FROM tb_locacao_old;
SELECT COUNT(*) FROM tb_cliente;

--Check combustivel
SELECT COUNT(DISTINCT idCombustivel) FROM tb_locacao_old;
SELECT COUNT(*) FROM tb_combustivel;


-- Check carros
SELECT COUNT(DISTINCT idCarro) FROM tb_locacao_old;
SELECT COUNT(*) FROM tb_carro;

-- Check vendedores
SELECT COUNT(DISTINCT idVendedor) FROM tb_locacao_old;
SELECT COUNT(*) FROM tb_vendedor;

-- Check carro_combustivel
SELECT COUNT(*) FROM tb_carro_combustivel;