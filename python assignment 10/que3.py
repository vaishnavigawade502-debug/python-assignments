#write a program which accepts one number and prints factorial of that number
def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact


def main():
    num = int(input("Enter a number: "))

    result = Factorial(num)

    print("Factorial is:", result)

if __name__ == "__main__":
    main()

Output:
Enter a number: 5
Factorial is: 120
