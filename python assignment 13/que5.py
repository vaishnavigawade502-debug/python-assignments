# Write a program which accepts marks displays grade condition example:>= distinction >= first class >=50 second class <50 fail

def DisplayGrade(Marks):
    if Marks >= 75:
        print("Distinction")
    elif Marks >= 60:
        print("First Class")
    elif Marks >= 50:
        print("Second Class")
    else:
        print("Fail")

def main():
    Marks = int(input("Enter marks: "))

    DisplayGrade(Marks)

if __name__ == "__main__":
    main()

Output:
Enter marks: 92
Distinction

Enter marks: 60
First Class

Enter marks: 52
Second Class

