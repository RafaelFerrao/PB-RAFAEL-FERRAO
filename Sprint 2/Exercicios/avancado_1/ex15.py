class Passaro:
    def voar(self):
        print(f"{type(self).__name__}")
        print("Voando...")

    def emitir_som(self):
        print(f"{type(self).__name__} emitindo som...")


class Pardal(Passaro):
    def emitir_som(self):
        super().emitir_som()
        print("Piu Piu")


class Pato(Passaro):
    def emitir_som(self):
        super().emitir_som()
        print("Quack Quack")


pato = Pato()

pato.voar()
pato.emitir_som()


pardal = Pardal()

pardal.voar()
pardal.emitir_som()
