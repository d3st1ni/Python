class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def info(self):
        return f"{self.name}, age {self.age}"

    def make_sound(self):
        return "..."


class Dog(Animal):
    def make_sound(self):
        return "Woof"


class Cat(Animal):
    def make_sound(self):
        return "Meow"


class Bird(Animal):
    def __init__(self, name, age, can_fly):
        super().__init__(name, age)
        self.can_fly = can_fly

    def make_sound(self):
        return "Chirp"

    def fly(self):
        if self.can_fly:
            return "Flying"
        return "Cannot fly"


def sound_report(animals):
    report = []
    for animal in animals:
        report.append(f"{animal.name}: {animal.make_sound()}")
    return report


print(sound_report([Dog("Rex", 3), Cat("Mia", 2)]))
# ['Rex: Woof', 'Mia: Meow']

print(sound_report([Dog("Rex", 3), Cat("Mia", 2), Bird("Rio", 1, True)]))
# ['Rex: Woof', 'Mia: Meow', 'Rio: Chirp']

print(sound_report([]))  # []
