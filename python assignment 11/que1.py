#write a program which accepts one number and checks whether it is prime or not

def ChkPrime(No):
    if No <= 1:
        return False
    for i in range(2, No):
        if No % i == 0:
            return False

    return True
def main():
    num = int(input("Enter a number: "))

    if ChkPrime(num):
        print("Number is Prime")
    else:
        print("Number is Not Prime")

if __name__ == "__main__":
    main()

Output:
Enter a number: 11
Number is Prime

