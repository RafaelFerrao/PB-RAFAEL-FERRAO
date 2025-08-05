import random


def mediana(list):
    n = len(list)

    if len(list) % 2 == 0:
        a = list[n // 2 - 1]
        b = list[n // 2]

        return (a + b) / 2
    else:
        return list[n // 2]


def media(list):
    n = len(list)
    return sum(list) / n


def valor_maximo(list):
    return max(list)


def valor_minimo(list):
    return min(list)


random_list = random.sample(range(500), 50)
random_list.sort()

mediana = mediana(random_list)
media = media(random_list)
max = valor_maximo(random_list)
min = valor_minimo(random_list)

print(f"Media: {media}, Mediana: {mediana}, Mínimo: {min}, Máximo: {max}")
