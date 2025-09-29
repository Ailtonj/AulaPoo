# Criando a classe

class Animal:
    # Iniciando a classe
    def __init__(self, nome, especie, idade):
        self.nome = nome
        self.especie = especie
        self.idade = idade

    # métodos
    def completar_1_ano(self):
        self.idade += 1
        print(f"{self.nome} fez aniversário, agora ele tem {self.idade} anos")


# instanciando objetos
cachorro = Animal("Mel", "cachorro", 5)
gato = Animal("Billy", "Gato", 3)
peixe = Animal("Nemo", "Peixe", 2)

# chamando métodos
cachorro.completar_1_ano()
cachorro.completar_1_ano()
gato.completar_1_ano()
peixe.completar_1_ano()
