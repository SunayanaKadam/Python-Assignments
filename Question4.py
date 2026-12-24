# Write a program which accepts one number and prints all even numbers till that number
# Input: 10
# Output: 2 4 6 8 10

def EvenNumbers(num):
    i = 1

    while i <= num:
        if i % 2 == 0:
            print(i)
        i = i + 1

No = int(input("Enter a number: "))
EvenNumbers(No)            