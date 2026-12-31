#Write a program which accepts one number from the user and returns the addition of its factors.

def SumFactors(No):
    Sum = 0

    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    return Sum

def main():
    print("Enter a number:")
    No = int(input())

    Ans = SumFactors(No)

    print("Addition of factors is:", Ans)

if __name__ == "__main__":
    main()


Output:
Enter a number:
7
Addition of factors is: 1
