# Write a program which accepts one number and prints all add numbers till that number.

def OddNumber(num):
    i = 1

    while i <= num:
        if i % 2 != 0:
            print(i)
        i = i + 1

No = int(input("Enter a number: "))
OddNumber(No)
