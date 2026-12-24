#write a program which accepts one number and checks whether it is palindrome or not

def ChkPalindrome(No):
    Temp = No
    Rev = 0

    while No > 0:
        Digit = No % 10
        Rev = (Rev * 10) + Digit
        No = No // 10

    if Temp == Rev:
        return True
    else:
        return False

def main():
    num = int(input("Enter a number: "))

    if ChkPalindrome(num):
        print("Number is Palindrome")
    else:
        print("Number is Not Palindrome")

if __name__ == "__main__":
    main()

Output:
Enter a number: 122
Number is Not Palindrome

Enter a number: 222
Number is Palindrome

