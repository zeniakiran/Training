# Program to find whether a number is prime or not

# Get a number from the user
number = int(input("Enter any number: "))

# Check if the number is greater than 1
if number > 1:

    # Check possible divisors
    for divisor in range(2, int(number ** 0.5) + 1):

        # Check if the number is completely divisible
        if number % divisor == 0:
            print(f"{number} is a composite number.")
            break

    else:
        # No divisor was found
        print(f"{number} is a prime number.")

else:
    print(f"{number} is not a prime number.")