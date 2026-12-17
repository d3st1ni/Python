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


class Shelter:
    def __init__(self):
        self._animals = []

    def add(self, animal):
        self._animals.append(animal)

    def names(self):
        result = []
        for animal in self._animals:
            result.append(animal.name)
        return result

    def sounds(self):
        return sound_report(self._animals)

    def remove(self, name):
        for i in range(len(self._animals)):
            if self._animals[i].name == name:
                self._animals.pop(i)
                return True
        return False


# Example from the task
shelter = Shelter()
shelter.add(Dog("Rex", 3))
shelter.add(Cat("Mia", 2))
print(shelter.remove("Rex"))  # True
print(shelter.names())        # ['Mia']

# Empty registry
empty = Shelter()
print(empty.names())            # []
print(empty.sounds())           # []
print(empty.remove("Missing"))  # False

# Polymorphic report
shelter = Shelter()
shelter.add(Dog("Rex", 3))
shelter.add(Cat("Mia", 2))
shelter.add(Bird("Rio", 1, True))
print(shelter.names())   # ['Rex', 'Mia', 'Rio']
print(shelter.sounds())  # ['Rex: Woof', 'Mia: Meow', 'Rio: Chirp']

# Remove and isolate
print(shelter.remove("Rex"))  # True
print(shelter.names())        # ['Mia', 'Rio']
print(shelter.remove("Rex"))  # False -> already removed
print(Shelter().names())      # [] -> a new Shelter is empty

# Duplicate names: only the first match is removed
shelter.add(Dog("Mia", 5))
print(shelter.sounds())       # ['Mia: Meow', 'Rio: Chirp', 'Mia: Woof']
print(shelter.remove("Mia"))  # True
print(shelter.sounds())       # ['Rio: Chirp', 'Mia: Woof']
