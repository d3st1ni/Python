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


animal = Animal("Unknown", 5)
dog = Dog("Rex", 3)
cat = Cat("Mia", 2)
kiwi = Bird("Kiwi", 2, False)
rio = Bird("Rio", 1, True)

print(animal.info(), animal.make_sound())  # Unknown, age 5 ...
print(dog.info(), dog.make_sound())        # Rex, age 3 Woof
print(cat.info(), cat.make_sound())        # Mia, age 2 Meow
print(kiwi.info(), kiwi.make_sound())      # Kiwi, age 2 Chirp

print(kiwi.fly())  # Cannot fly
print(rio.fly())   # Flying
