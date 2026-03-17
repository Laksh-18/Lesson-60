# Program to check if given number is prime or not

from math import sqrt

number = int(input("Enter a number: "))
print("\n")

# If given number greater than 1
if number > 1:

    # Check if number is divisible from 2 to another number/2
    for i in range(2, int(sqrt(number)) + 1):

        # if divisible by any number it is not a prime number
        if (number % i) == 0:
            print(number, "is not a prime number")
            break
    else:
        print(number, "is a prime number")

else:
    print(number, "is not a prime number")