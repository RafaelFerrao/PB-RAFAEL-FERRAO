with open("estudantes.csv", "r") as file:
    input = file.read()


estudantes = input.strip().splitlines()

estudantes = map(lambda E: E.split(","), estudantes)

# ('Estudante', [nota1, nota2, nota3, ..., notaN])
estudantes = map(lambda E: (E[0], list(map(int, E[1:]))), estudantes)

# ('Estudante', [maiorNota1, maiorNota2, maiorNota3])
estudantes = map(lambda E: (E[0], sorted(E[1], reverse=True)[:3]), estudantes)

# ('Estudante', [maiorNota1, maiorNota2, maiorNota3], media)
estudantes = map(lambda E: (E[0], E[1], round(sum(E[1]) / 3, 2)), estudantes)


estudantes = sorted(estudantes, key=lambda E: E[0])


for estudante in estudantes:
    print(f"Nome: {estudante[0]} Notas: {estudante[1]} Média: {estudante[2]}")
