# Write a lambda function which accepts Two numbers and returns addition

Add = lambda No1, No2: No1 + No2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    Result = Add(num1, num2)

    print("Addition is:", Result)


if __name__ == "__main__":
    main()


Output:
Enter first number: 12
Enter second number: 12
Addition is: 24
