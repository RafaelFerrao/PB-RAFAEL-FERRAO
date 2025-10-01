import names

import random, time, os

random.seed(40)

unique_names = 39080
random_names = 10_000_000

name_list = []
for _ in range(unique_names):
    name_list.append(names.get_full_name())
    print(f"\rGenerating unique names: {_+1}/{unique_names}", end="")

print()

data = []
for _ in range(random_names):
    data.append(random.choice(name_list))
    if (_ + 1) % 100000 == 0:
        print(f"\rGenerating random names: {_+1}/{random_names}", end="")

del name_list

with open("dados/nomes_aleatorios.txt", "w") as f:
    for name in data:
        f.write(name + "\n")

