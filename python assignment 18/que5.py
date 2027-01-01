#Write a program which accepts N numbers from the user and stores them into a List. Return addition of all prime numbers from that List.
#Main Python file accepts N numbers from the user and passes each number to ChkPrime() function, which is part of our user-defined module named MarvellousNum.
#Name of the function from the main Python file should be ListPrime().

import MarvellousNum

def ListPrime(No):
    Sum = 0

    for i in No:
        if MarvellousNum.ChkPrime(i):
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

    Ret = ListPrime(Data)

    print("Addition of prime numbers:", Ret)


if __name__ == "__main__":
    main()


Output:
Enter number of elements:
11
Enter elements:
3
4
5
45
34
12
3
76
9
18
41
Addition of prime numbers: 52
