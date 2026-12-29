# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5

def main():
    Numbers = [10, 15, 20, 30, 45, 50, 60]

    Result = list(filter(lambda No: No % 3 == 0 and No % 5 == 0, Numbers))

    print("Original list:", Numbers)
    print("Numbers divisible by 3 and 5:", Result)


if __name__ == "__main__":
    main()


Output:
Original list: [10, 15, 20, 30, 45, 50, 60]
Numbers divisible by 3 and 5: [15, 30, 45, 60]
