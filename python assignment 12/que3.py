# Write a program which accepts two numbers and prints addition,substraction,multiplication and division
def Calculate(No1, No2):
    print("Addition is:", No1 + No2)
    print("Subtraction is:", No1 - No2)
    print("Multiplication is:", No1 * No2)

    if No2 != 0:
        print("Division is:", No1 / No2)
    else:
        print("Division is not possible")


def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    Calculate(num1, num2)


if __name__ == "__main__":
    main()

Output:
Enter first number: 12
Enter second number: 34
Addition is: 46
Subtraction is: -22
Multiplication is: 408
Division is: 0.35294117647058826
