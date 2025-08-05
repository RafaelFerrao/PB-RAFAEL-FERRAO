def conta_vogais(texto: str) -> int:
    vogais = {"a", "e", "i", "o", "u"}

    texto_filtrado = filter(lambda char: char.lower() in vogais, texto)

    texto_filtrado = list(texto_filtrado)

    print(texto_filtrado)

    return len(texto_filtrado)
