# Write a lambda function using filter() which accepts a list of numbers and returns a list of odd number

def main():
    Numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    Result = list(filter(lambda No: No % 2 != 0, Numbers))

    print("Original list:", Numbers)
    print("Odd numbers:", Result)


if __name__ == "__main__":
    main()


Output:
Original list: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Odd numbers: [1, 3, 5, 7, 9]
