class Aviao:

    def __init__(self, modelo, velocidade_maxima, capacidade):
        self.modelo = modelo
        self.velocidade_maxima = velocidade_maxima
        self.capacidade = capacidade
        self.cor = "azul"

    def __str__(self):
        return f"O avião de modelo {self.modelo} possui uma velocidade máxima de {self.velocidade_maxima}, capacidade para {self.capacidade} passageiros e é da cor {self.cor}."


avioes = []

avioes.append(Aviao(modelo="BOEING456", velocidade_maxima=1500, capacidade=400))
avioes.append(Aviao(modelo="Embraer Praetor 600", velocidade_maxima=863, capacidade=14))
avioes.append(Aviao(modelo="Antonov An-2", velocidade_maxima=258, capacidade=12))

for aviao in avioes:
    print(aviao)
