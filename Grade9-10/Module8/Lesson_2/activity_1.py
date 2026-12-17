# Recipe Explorer
# Python 3 standard library only

# PART 1: Create recipe details using tuples
recipe_one = ("Pasta Arrabiata", "Italian", 20, "Medium")
recipe_two = ("Veg Burrito", "Mexican", 45, "Hard")

recipe_collection = (recipe_one, recipe_two)

print("First recipe:", recipe_one)


# PART 2: Access information from tuples
print("Recipe name:", recipe_one[0], "| Difficulty:", recipe_one[-1])
print("Burrito preparation time:", recipe_collection[1][2])
print("Cuisine and cooking time:", recipe_one[1:3])


# PART 3: Display all details using a loop
print("Pasta recipe details:")

for info in recipe_one:
    print(" -", info)


# PART 4: Create ingredient collections
pasta_ingredients = ["tomato", "garlic", "olive oil", "chilli", "pasta", "garlic"]

burrito_ingredients = {"rice", "oregano", "garlic", "onion", "tomato", "spices"}

unique_pasta = set(pasta_ingredients)

print("Unique pasta ingredients:", len(unique_pasta), sorted(unique_pasta))


# PART 5: Add and remove ingredients
new_item = input("Enter an extra ingredient for pasta: ")

unique_pasta.add(new_item)
unique_pasta.discard("chilli")
unique_pasta.discard("basil")

print("Pasta ingredients after changes:", sorted(unique_pasta))


# PART 6: Compare ingredients using set operations
combined_items = unique_pasta.union(burrito_ingredients)

common_items = unique_pasta.intersection(burrito_ingredients)

pasta_only = unique_pasta.difference(burrito_ingredients)

different_items = unique_pasta.symmetric_difference(burrito_ingredients)

print("All ingredients:", sorted(combined_items))
print("Common ingredients:", sorted(common_items))
print("Only in pasta:", sorted(pasta_only))
print("Different ingredients:", sorted(different_items))


# PART 7: Check set membership and empty sets
print("Does pasta contain garlic?", "garlic" in unique_pasta)

print("Type of empty braces:", type({}).__name__,
      "| Type of empty set:", type(set()).__name__)

print("Common items with an empty set:", unique_pasta.intersection(set()))