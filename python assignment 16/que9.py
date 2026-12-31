#  Write a program which displays the first 10 even numbers on the screen. 

Write a program which displays the first 10 even numbers on the screen.

def Display():
    for i in range(1, 11):
        print(i * 2, end=" ")


def main():
    Display()


if __name__ == "__main__":
    main()


Output:
2 4 6 8 10 12 14 16 18 20
