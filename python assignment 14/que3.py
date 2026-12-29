# write a lambda function which accepts two numbers and returns maximum number.

Maximum = lambda No1, No2: No1 if No1 > No2 else No2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    Result = Maximum(num1, num2)

    print("Maximum number is:", Result)


if __name__ == "__main__":
    main()

Output:
Enter first number: 2
Enter second number: 4
Maximum number is: 4
