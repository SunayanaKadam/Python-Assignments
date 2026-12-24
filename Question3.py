# Write a program which accepts one number and prints factorial of that number
# Input: 5
# Output: 120

def Factorial(num):
    fact = 1

    for i in range(1, num + 1):
        fact = fact * i

    print(fact) 


No = int(input("Enter a number: "))
Factorial(No)




