class Animal:
    def __init__(self, name, legs):
        self.name = name
        self.legs = legs
class Dog(Animal):
    def __init__(self, name, dog_breed, legs):
        super().__init__(name, legs)
        self.dog_breed = dog_breed
    def display(self):
        print(f"Name: {self.name}, Breed: {self.dog_breed}, Legs: {self.legs}")

a1 = Animal("Bear", 2)
d1 = Dog("Bruno", "German Shepherd", 4)

print(f"Animal: {a1.name}, Legs: {a1.legs}")
d1.display()
d1=Dog('German','German Shepherd',4)