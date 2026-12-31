#Write a program which accepts one number from the user and checks whether the number is prime or not.

def ChkPrime(No):
    Count = 0

    for i in range(1, No + 1):
        if No % i == 0:
            Count = Count + 1

    if Count == 2:
        return True
    else:
        return False

def main():
    print("Enter a number:")
    No = int(input())

    Ans = ChkPrime(No)

    if Ans == True:
        print("It is Prime Number")
    else:
        print("It is Not a Prime Number")

if __name__ == "__main__":
    main()

Output:
Enter a number:
22
It is Not a Prime Number
