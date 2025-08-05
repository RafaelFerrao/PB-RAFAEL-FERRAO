# Verifique se cada uma das palavras da lista ['maça', 'arara', 'audio', 'radio', 'radar', 'moto'] é ou não um palíndromo.

palavras = ["maça", "arara", "audio", "radio", "radar", "moto"]


def verifica_palindromo(palavra):
    left_p = 0
    right_p = len(palavra) - 1

    while left_p < right_p:
        if palavra[left_p] != palavra[right_p]:
            return False
        left_p += 1
        right_p -= 1

    return True


for palavra in palavras:
    if verifica_palindromo(palavra):
        print(f"A palavra: {palavra} é um palíndromo")
    else:
        print(f"A palavra: {palavra} não é um palíndromo")
