# MY MINI FOOD STORE

# PART 1 - DATA TYPES

item = "Burger"
cost = 2.50
stock = 8
available = True

print("Item:", item)
print("Cost: $", cost)
print("Quantity:", stock)
print("Available:", available)

print(type(item))
print(type(cost))
print(type(stock))
print(type(available))


# PART 2 - MATH OPERATIONS

value = cost * stock

print("Stock value: $", value)
print("Discounted price: $", cost - 0.50)
print("Twice the quantity:", stock + stock)


# PART 3 - COMPARISON OPERATORS

print("Is cost less than $3?", cost < 3)
print("Are there more than 5 items?", stock > 5)
print("Does the item cost $2.50?", cost == 2.50)


# PART 4 - WORKING WITH STRINGS

store = "Happy" + " " + "Meals"

print("Store name:", store)
print("Length of item name:", len(item))
print("Starting letter:", item[0])


# PART 5 - SWAPPING VALUES

first_price = 2.50
second_price = 4.00

print("Original prices:", first_price, second_price)

# Exchange the two prices
holder = first_price
first_price = second_price
second_price = holder

print("Updated prices:", first_price, second_price)