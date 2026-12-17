class Pet:
    def __init__(self, name, energy=50):
        self.name = name
        self._set_energy(energy)

    def _set_energy(self, value):
        self._energy = max(0, min(100, value))

    @property
    def energy(self):
        return self._energy

    def rest(self):
        self._set_energy(self._energy + 20)
        return self._energy

    def play(self):
        self._set_energy(self._energy - 15)
        return self._energy


print(Pet("Milo", 95).rest())  # 100
print(Pet("Milo", 5).play())   # 0

pet = Pet("Luna")
print(pet.energy)  # 50
print(pet.play())  # 35
print(pet.play())  # 20
print(pet.rest())  # 40

print(Pet("Max", 150).energy)  # 100
print(Pet("Max", -20).energy)  # 0

# pet.energy = 500  # AttributeError: energy is a read-only property
