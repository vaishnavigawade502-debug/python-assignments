#Write a program which accepts a number from the user and prints that number of "*" on the screen.

def Display(No):
    for i in range(No):
        print("*", end=" ")


def main():
    num = int(input("Enter a number: "))
    Display(num)


if __name__ == "__main__":
    main()


Output:
Enter a number: 34
* * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *
  
Enter a number: 5
* * * * *
