#write a program which accepts one number and prints the factors
def DisplayFactors(No):
    for i in range(1, No + 1):
        if No % i == 0:
            print(i)


def main():
    num = int(input("Enter a number: "))

    DisplayFactors(num)


if __name__ == "__main__":
    main()

Output:
Enter a number: 12
1
2
3
4
6
12
