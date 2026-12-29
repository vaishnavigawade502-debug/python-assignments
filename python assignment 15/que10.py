# Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers.

def main():
    Numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    Result = list(filter(lambda No: No % 2 == 0, Numbers))

    Count = len(Result)

    print("Even numbers:", Result)
    print("Count of even numbers:", Count)


if __name__ == "__main__":
    main()



Output:
Even numbers: [2, 4, 6, 8, 10]
Count of even numbers: 5
