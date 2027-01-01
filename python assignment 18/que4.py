#Write a program which accepts N numbers from the user and stores them into a List. Accept one another number from the user and return the frequency of that number from the List.

ef ListFrequency(No, Value):
    Count = 0

    for i in No:
        if i == Value:
            Count = Count + 1

    return Count


def ListFrequency(No, Value):
    Count = 0

    for i in No:
        if i == Value:
            Count = Count + 1

    return Count


def main():
    print("Enter number of elements:")
    Size = int(input())

    Data = []

    print("Enter elements:")
    for i in range(Size):
        Num = int(input())
        Data.append(Num)

    print("Enter number to search:")
    Value = int(input())

    Ret = ListFrequency(Data, Value)

    print("Frequency is:", Ret)


if __name__ == "__main__":
    main()

Output:
Enter number of elements:
11
Enter elements:
3
4
6
78
6
5
6
45
34
23
12
Enter number to search:
5
Frequency is: 1
