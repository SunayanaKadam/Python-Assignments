# Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number. 
# Input 10 20
# Output 20 is greater

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))


def ChkGreater(a,b):
    if a > b:
        print("a is greater than b")
    elif b > a:
        print("b is greater than a")
    else:
        print("Both number are equal")


ChkGreater(num1, num2)





    


