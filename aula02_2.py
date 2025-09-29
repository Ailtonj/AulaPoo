class Personagem:

    def __init__(self, nome):
        self._nome = nome
        self._hp = 100

    @property
    def nome(self):
        return self._nome

    @property
    def hp(self):
        return self._hp

    @nome.setter
    def nome(self, nome):
        self._nome = nome

    def sofrer_dano(self, valor):
        self._hp = max(0, self.hp - valor)

    def curar(self, valor):
        self._hp = min(100, self.hp + valor)


p1 = Personagem("Héroi")
print(f"Nome: {p1.nome}")

print(f"HP inicial: {p1.hp}")

p1.sofrer_dano(30)
print(f"HP após o dano: {p1.hp}")

p1.curar(50)
print(f"HP após a cura: {p1.curar}")

p1.nome = "João"
print(f"Novo nome: {p1.nome}")
