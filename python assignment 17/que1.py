# Create a module named Arithmetic which contains 4 functions: Add() for addition, Sub() for subtraction, Mult() for multiplication and Div() for division. All functions accept two parameters as numbers and perform the operation. Write a Python program which calls all the functions from the Arithmetic module by accepting the parameters from the user.

import Arithmetic
def main():
    print("Enter first number:")
    No1 = int(input())

    print("Enter second number:")
    No2 = int(input())

    Ans = Arithmetic.Add(No1, No2)
    print("Addition is:", Ans)

    Ans = Arithmetic.Sub(No1, No2)
    print("Subtraction is:", Ans)

    Ans = Arithmetic.Mult(No1, No2)
    print("Multiplication is:", Ans)

    Ans = Arithmetic.Div(No1, No2)
    print("Division is:", Ans)

if __name__ == "__main__":
    main()


Output:
Enter first number:
12
Enter second number:
34
Addition is: 46
Subtraction is: -22
Multiplication is: 408
Division is: 0.35294117647058826
