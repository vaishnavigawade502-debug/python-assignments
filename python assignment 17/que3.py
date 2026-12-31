#Write a program which accepts one number from the user and returns its factorial.

def Factorial(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact

def main():
    print("Enter a number:")
    No = int(input())

    Ans = Factorial(No)

    print("Factorial is:", Ans)

if __name__ == "__main__":
    main()


Output:
Enter a number:
5
Factorial is: 120
