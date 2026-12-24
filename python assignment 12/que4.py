#write a program which accepts one number and prints that many numbers starting from 1

def Display(No):
    for i in range(1, No + 1):
        print(i)


def main():
    num = int(input("Enter a number: "))

    Display(num)


if __name__ == "__main__":
    main()

Output:
Enter a number: 12
1
2
3
4
5
6
7
8
9
10
11
12
