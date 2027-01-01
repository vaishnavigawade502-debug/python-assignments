#Write a program which accepts N numbers from the user and stores them into a List. Return the maximum number from that List.

def ListMax(No):
    Max = No[0]

    for i in No:
        if i > Max:
            Max = i

    return Max


def main():
    print("Enter number of elements:")
    Size = int(input())

    Data = []

    print("Enter elements:")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Ret = ListMax(Data)

    print("Maximum number is:", Ret)


if __name__ == "__main__":
    main()


Output:
Enter number of elements:
7
Enter elements:
13
5
45
7
4
56
34
Maximum number is: 56
