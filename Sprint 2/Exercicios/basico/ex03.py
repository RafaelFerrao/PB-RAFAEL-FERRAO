primeirosNomes = ["Joao", "Douglas", "Lucas", "José"]
sobreNomes = ["Soares", "Souza", "Silveira", "Pedreira"]
idades = [19, 28, 25, 31]

info_pessoas = zip(primeirosNomes, sobreNomes, idades)

for i, (nome, sobrenome, idade) in enumerate(info_pessoas):
    print(f"{i} - {nome} {sobrenome} está com {idade} anos")
