#write a program which accepts one number and prints all odd numbers till number
def DisplayOdd(No):
    for i in range(1, No + 1, 2):
        print(i)


def main():
    num = int(input("Enter a number: "))

    DisplayOdd(num)


if __name__ == "__main__":
    main()

Output:
Enter a number: 10
1
3
5
7
9
