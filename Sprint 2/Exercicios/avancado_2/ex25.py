from functools import reduce


def maiores_que_media(conteudo: dict) -> list:

    soma = reduce(lambda soma, item: soma + item[1], conteudo.items(), 0)
    media = soma / len(conteudo)

    result = filter(lambda item: item[1] > media, conteudo.items())
    result = sorted(result, key=lambda item: item[1])

    return list(result)


produtos = {"arroz": 4.99, "feijão": 3.49, "macarrão": 2.99, "leite": 3.29, "pão": 1.99}


maiores_que_media(produtos)
