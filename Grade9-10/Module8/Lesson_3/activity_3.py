# Parrot Bird Activity
# Python 3 standard library only


# PART 1: Create the Parrot class
class Parrot:
    species = "bird"

    # Constructor to initialise parrot information
    def __init__(self, name, age):
        self.name = name

        if age < 0:
            age = 0

        self.age = age


# PART 2: Create two parrot objects
first_name = input("Enter the first parrot's name: ")

parrot1 = Parrot(first_name, 10)
parrot2 = Parrot("Woo", 15)

# Display species information
print(parrot1.name, "belongs to the species:", parrot1.species)
print(parrot2.name, "belongs to the species:", Parrot.species)

# Display parrot ages
print(parrot1.name, "is", parrot1.age, "years old")
print(parrot2.name, "is", parrot2.age, "years old")


# PART 3: Check an invalid age
parrot3 = Parrot("Ghost", -3)

print(parrot3.name, "is", parrot3.age, "years old")