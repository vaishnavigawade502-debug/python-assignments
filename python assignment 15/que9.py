# Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

def main():
    Numbers = [1, 2, 3, 4, 5]

    Result = reduce(lambda No1, No2: No1 * No2, Numbers)

    print("Product of all elements is:", Result)


if __name__ == "__main__":
    main()


Output:
Product of all elements is: 120
