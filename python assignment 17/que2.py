#Write a program which accepts one number and displays the below pattern.
#Output:
#*   *   *   *   *
#*   *   *   *   *
#*   *   *   *   *
#*   *   *   *   *
#*   *   *   *   *

def DisplayPattern(No):
    for i in range(No):
        for j in range(No):
            print("*", end="   ")
        print()

def main():
    print("Enter a number:")
    No = int(input())

    DisplayPattern(No)

if __name__ == "__main__":
    main()

Output:
Enter a number:
5
*   *   *   *   *
*   *   *   *   *
*   *   *   *   *
*   *   *   *   *
*   *   *   *   *
