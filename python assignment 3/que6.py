import sys

x = input("Enter a value: ")

print("Data type:", type(x))
print("Memory address:", id(x))
print("Size in bytes:", sys.getsizeof(x))


Output:
Enter a value: 12
Data type: <class 'str'>
Memory address: 1732116968336
Size in bytes: 43
