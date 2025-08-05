class Calculo:
    def __init__(self, X, Y):
        self.X = X
        self.Y = Y

    def soma(self):
        print(f"Somando: {self.X}+{self.Y} = {self.X + self.Y}")

    def subtrai(self):
        print(f"Subtraindo: {self.X}-{self.Y} = {self.X - self.Y}")


calc = Calculo(4, 5)

calc.soma()
calc.subtrai()
