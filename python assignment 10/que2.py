#write a program which accepts one number and prints sum of first N natural numbers
def SumNatural(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

    return Sum


def main():
    num = int(input("Enter a number: "))

    result = SumNatural(num)

    print("Sum of natural numbers is:", result)


if __name__ == "__main__":
    main()

Output:
Enter a number: 5
Sum of natural numbers is: 15
