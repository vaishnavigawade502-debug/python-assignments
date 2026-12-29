# Write a lambda function which accepts Two numbers and returns multiplication

Multiply = lambda No1, No2: No1 *  No2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    Result = Multiply(num1, num2)

    print("Multiplication is:", Result)


if __name__ == "__main__":
    main()



Output:
Enter first number: 12
Enter second number: 12
Multiplication is: 144
