#write a program which accepts one number and checks whether it is perfect number or not

def ChkPerfect(No):
    Sum = 0
    for i in range(1, No):
        if No % i == 0:
            Sum = Sum + i

    if Sum == No:
        return True
    else:
        return False
def main():
    num = int(input("Enter a number: "))

    if ChkPerfect(num):
        print("Number is Perfect")
    else:
        print("Number is Not Perfect")

if __name__ == "__main__":
    main()

Output:
Enter a number: 6
Number is Perfect

Enter a number: 9
Number is Not Perfect


