def calcular_valor_maximo(operadores, operandos) -> float:

    ops = {
        "+": (lambda x, y: x + y),
        "-": (lambda x, y: x - y),
        "/": (lambda x, y: x / y),
        "*": (lambda x, y: x * y),
        "%": (lambda x, y: x % y),
    }

    return max(map(lambda op: ops[op[0]](*op[1]), zip(operadores, operandos)))


operadores = ["+", "-", "*", "/", "+"]
operandos = [(3, 6), (-7, 4.9), (8, -8), (10, 2), (8, 4)]

print(calcular_valor_maximo(operadores, operandos))
