def ChkGreater():
    num1=int(input("Enter first number:"))
    num2=int(input("Enter second number:"))

    if num1>num2:
        print("Greater number is:",num1)
    elif num2>num1:
         print("Greater number is:",num2)
    else:
         print("Both numbers are equal")

ChkGreater()

Output:
Enter first number:10
Enter second number:15
Greater number is: 15
