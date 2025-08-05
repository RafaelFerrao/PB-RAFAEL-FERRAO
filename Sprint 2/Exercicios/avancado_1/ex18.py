class Ordenadora:

    def __init__(self, listaBaguncada):
        self.listaBaguncada = listaBaguncada

    def ordenacaoCrescente(self):
        self.listaBaguncada.sort()
        return self.listaBaguncada

    def ordenacaoDecrescente(self):
        self.listaBaguncada.sort()
        self.listaBaguncada.reverse()
        return self.listaBaguncada


obj1 = Ordenadora([3, 4, 2, 1, 5])
obj2 = Ordenadora([9, 7, 6, 8])


print(obj1.ordenacaoCrescente())

print(obj2.ordenacaoDecrescente())
