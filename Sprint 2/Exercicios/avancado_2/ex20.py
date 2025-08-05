# Leitura // Limpeza
with open("number.txt", "r") as file:
    num_list = list(map(lambda x: int(x.strip()), file))

# Filtragem
num_list = filter(lambda x: x % 2 == 0, num_list)

# Ordena
num_list = sorted(num_list)
top_5 = num_list[-5:]

# Ordem decrescente
top_5.reverse()
print(top_5)

# Soma
print(sum(top_5))
