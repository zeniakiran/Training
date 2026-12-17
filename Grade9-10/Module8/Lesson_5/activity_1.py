# Animal Sound Show
# Python 3 standard library only

from abc import ABC, abstractmethod
import inspect


# PART 1: Create the parent Animal class
class Animal(ABC):

    def __init__(self, animal_name, animal_habitat):
        self.name = animal_name
        self.habitat = animal_habitat

    # Common method inherited by all child classes
    def display(self):
        print(f"Animal: {self.name} | Lives in: {self.habitat}")

    # Abstract method that every child class must define
    @abstractmethod
    def speak(self):
        pass


# PART 2: Create the Dog child class
class Dog(Animal):

    def __init__(self, animal_name, animal_habitat, dog_breed):
        Animal.__init__(self, animal_name, animal_habitat)
        self.breed = dog_breed

    def speak(self):
        print(f"{self.name} ({self.breed}) makes a sound: Woof! Woof!")


# PART 3: Create the Parrot child class
class Parrot(Animal):

    def __init__(self, animal_name, animal_habitat, words):
        super().__init__(animal_name, animal_habitat)

        if words == "":
            words = "Hello"

        self.phrase = words

    def speak(self):
        print(f"{self.name} repeats: {self.phrase}! {self.phrase}!")


# PART 4: Create the Lion child class
class Lion(Animal):

    def __init__(self, animal_name, animal_habitat, lion_pride):
        super().__init__(animal_name, animal_habitat)
        self.pride = lion_pride

    def speak(self):
        print(f"{self.name} (Pride: {self.pride}) makes a sound: ROARRR!")


# PART 5: Create a function to run the animal show
def start_show(animal_list):

    if len(animal_list) == 0:
        print("There are no animals in the show!")

    for creature in animal_list:
        creature.display()
        creature.speak()


# PART 6: Create animal objects
name_input = input("Enter the dog's name: ")

animal_show = [
    Dog(name_input, "Home", "Labrador"),
    Parrot("Polly", "Jungle", "Pretty bird"),
    Parrot("Kiwi", "Jungle", ""),
    Lion("Simba", "Savannah", "Pride Rock")
]

print("=== Welcome to the Animal Sound Show ===")

start_show(animal_show)

# Check what happens when the list is empty
start_show([])


# PART 7: Check abstract classes and inheritance
print("Is Animal an abstract class?", inspect.isabstract(Animal))

print(
    "Is the first animal an Animal?",
    isinstance(animal_show[0], Animal),
    "| Is it a Parrot?",
    isinstance(animal_show[0], Parrot)
)

print("Lion's inheritance order:", [cls.__name__ for cls in Lion.__mro__])