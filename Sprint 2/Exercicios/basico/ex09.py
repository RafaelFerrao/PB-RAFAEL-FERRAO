class Lampada:
    def __init__(self, ligada=False):
        self.ligada = ligada

    def liga(self):
        self.ligada = True

    def desliga(self):
        self.ligada = False

    def esta_ligada(self):
        return self.ligada


lamp = Lampada()

lamp.liga()
print("A lâmpada está ligada?", lamp.esta_ligada())

lamp.desliga()
print("A lâmpada está ligada?", lamp.esta_ligada())
