# Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5

def main():
    Names = ["Apple", "Banana", "Orange", "Cat", "Python", "Mango"]

    Result = list(filter(lambda Name: len(Name) > 5, Names))

    print("Original list:", Names)
    print("Strings having length greater than 5:", Result)


if __name__ == "__main__":
    main()



Output:
Strings having length greater than 5: ['Banana', 'Orange', 'Python']
