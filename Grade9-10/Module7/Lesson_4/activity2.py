# Program to create a triangle using stars

# Ask the user for the height of the triangle
rows = int(input("How many rows do you want? "))

# Loop through each row
for row in range(1, rows + 1):

    # Print stars in the current row
    for col in range(row):
        print("*", end=" ")

    # Move to the next line
    print()