#Write a program which accepts N numbers from the user and stores them into a List. Return the minimum number from that List.

def ListMin(No):
    Min = No[0]

    for i in No:
        if i < Min:
            Min = i

    return Min


def main():
    print("Enter number of elements:")
    Size = int(input())

    Data = []

    print("Enter elements:")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Ret = ListMin(Data)

    print("Minimum number is:", Ret)


if __name__ == "__main__":
    main()


Output:
Enter number of elements:
4
Enter elements:
13
5
45
7
Minimum number is: 5
