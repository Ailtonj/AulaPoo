

class Personagem:

    def __init__(self, nome):
        self._nome = nome
        self._hp = 100

    def get_nome(self):
        return self._nome

    def set_nome(self, nome):
        self._nome = nome

    def get_hp(self):
        return self._hp

    def sofrer_dano(self, valor):
        if valor >= self._hp:
            self._hp = 0
        else:
            self._hp -= valor

    def curar_valor(self, valor):
        self._hp += valor
        if self._hp > 100:
            self._hp = 100


p1 = Personagem("Heroi")
print(f"Nome: {p1.get_nome()}")
print(f"HP inicial: {p1.get_hp()}")

p1.sofrer_dano(30)
print(f"HP após o dano: {p1.get_hp()}")

p1.curar_valor(50)
print(f"HP após a cura: {p1.get_hp()}")

p1.set_nome("João")
print(f"Novo nome: {p1.get_nome()}")
