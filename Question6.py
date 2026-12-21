# Write a program to display:
# Data type
# Memory address
# Size in bytes
# of a variable entered by the user

from sys import getsizeof
x = int(input("Enter a number: "))

print("Data type:", type(x))
print("Memory address:", id(x))
print("Size in bytes:", getsizeof(x))

