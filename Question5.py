# Write a program which accepts one number and checks whether it is divisible by 3 and 5
# input : 15
# output : Divisible by 3 and 5

def CheckDivisible(No):
    if (No % 3 == 0 and No % 5 == 0):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")

number = int(input("Enter a number: "))        
CheckDivisible(number)


