#  Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements

from functools import reduce

def main():
    Numbers = [1, 2, 3, 4, 5]

    Result = reduce(lambda No1, No2: No1 + No2, Numbers)

    print("Addition of all elements is:", Result)


if __name__ == "__main__":
    main()


Output:
Addition of all elements is: 15
