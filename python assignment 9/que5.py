#write a program which accepts one number and checks whether it is divisible by 3 and 5.
def ChkDivisible(No):
    if No % 3== 0 and No % 5 == 0:
        print("Number is divisible by 3 and 5")
    else:
         print("Number is not divisible by 3 and 5")

Num=int(input("Enter a number:"))
ChkDivisible(Num)

Output:
Enter a number:15
Number is divisible by 3 and 5
