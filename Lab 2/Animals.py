class Animal():
    def __init__(self, name, species = "animal", sound = "hi"):
        self.name = name
        self.sound = sound
        self.species = species
    def __repr__(self):
        return f"Animal({self.name}, {self.species}, {self.sound})"
    def speak(self):
        return f"{self.name}, a {self.species}, says {self.sound}!"
class Dog(Animal):
    def __init__(self, name, is_good_boy = True):
        super().__init__(name, species="dog", sound="ruff")
        self.is_good_boy = is_good_boy
    def __repr__(self):
        return f"Dog({self.name})"
class Cat(Animal):
    def __repr__(self):
        return f"Cat({self.name}, {self.species}, {self.sound})"
a1 = Animal("Arthur", "Ardvark")
d1 = Dog("Doug")
c1 = Cat("Caroline", "calico cat", "meow")
print(a1, d1, c1)
# Animal(Arthur, Ardvark, hi) Dog(Doug) Cat(Caroline, calico cat, meow)
print(a1.speak(), d1.speak(), c1.speak())
