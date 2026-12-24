# Write a program which accepts one number and print sum of first N natural numbers
# Input: 5
# Output: 15

def Sum(num):
    i = 1
    total = 0

    while i <= num:
        total = total + i
        i = i + 1
    
    print(total)

No = int(input("Enter a number: "))
Sum(No)
