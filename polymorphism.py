class Animal:
    def move(self):
        print("This animal moves in some way.")

class Dog(Animal):
    def move(self):
        print("The dog runs 🐕")

class Bird(Animal):
    def move(self):
        print("The bird flies 🕊️")

class Fish(Animal):
    def move(self):
        print("The fish swims 🐟")


# Example usage
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()  # Same method name, different behavior
