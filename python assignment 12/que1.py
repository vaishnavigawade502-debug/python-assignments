#write a program which accepts one character and checks whether it is vowel or consonant
def ChkVowel(Char):
    if Char in ('a', 'e', 'i', 'o', 'u'):
        return True
    else:
        return False

def main():
    ch = input("Enter a character: ")

    ch = ch.lower()

    if len(ch) != 1 or not ch.isalpha():
        print("Please enter a single alphabet")
    elif ChkVowel(ch):
        print("Character is Vowel")
    else:
        print("Character is Consonant")
if __name__ == "__main__":
    main()

Output:
Enter a character: A
Character is Vowel

Enter a character: B
Character is Consonant
