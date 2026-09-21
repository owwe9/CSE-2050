class Foo():
    def __init__(self, name, profession):
        self.name = name
        self.profession = profession
    def __repr__(self):
        return f"Foo({self.name}, {self.profession})"
    def speak(self):
        return f"{self.name} says hello!"
f1 = Foo("Joe","Plumber")
print(f1.speak())
print(f1.__repr__())