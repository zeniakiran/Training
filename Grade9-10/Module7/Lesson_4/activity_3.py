# Program to add the first 10 counting numbers

result = 0
count = 1

# Repeat until count reaches 10
while count <= 10:
    result = result + count
    count = count + 1

print(f"Total sum of first 10 numbers: {result}")