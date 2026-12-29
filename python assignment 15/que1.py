# Write a lambda function using map() which accepts a list of numbers and returns a list of squares  of each number

def main():
    Numbers = [1, 2, 3, 4, 5]

    Result = list(map(lambda No: No * No, Numbers))

    print("Original list:", Numbers)
    print("Square of numbers:", Result)


if __name__ == "__main__":
    main()



Output:
Original list: [1, 2, 3, 4, 5]
Square of numbers: [1, 4, 9, 16, 25]
