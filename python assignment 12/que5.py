# Write a program which accepts one number and prints that many numbers in reverse order

def Display(No):
    for i in range(No, 0, -1):
        print(i)


def main():
    num = int(input("Enter a number: "))

    Display(num)
if __name__ == "__main__":
    main()


Output:
Enter a number: 5
5
4
3
2
1
