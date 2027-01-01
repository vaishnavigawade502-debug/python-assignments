#Write a program which accepts N numbers from the user and stores them into a List. Return addition of all elements from that List.

def ListSum(No):
    Sum = 0

    for i in No:
        Sum = Sum + i

    return Sum

def ListSum(No):
    Sum = 0

    for i in No:
        Sum = Sum + i

    return Sum


def main():
    print("Enter number of elements:")
    Size = int(input())

    Data = []

    print("Enter elements:")
    for i in range(Size):
        Value = int(input())
        Data.append(Value)

    Ret = ListSum(Data)

    print("Addition of all elements:", Ret)


if __name__ == "__main__":
    main()


Output:
Enter number of elements:
6
Enter elements:
13
5
7
45
6
7
Addition of all elements: 83
