# Write a program which accepts one number and check whether it is prime or not
# Input: 11
#  Output: Prime Number

def CheckPrime(num):
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            return

    print("Prime Number")


No = int(input("Enter a number: "))
CheckPrime(No)


        
