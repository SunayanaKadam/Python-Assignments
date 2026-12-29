# Write a lambda function which accepts two numbers and return addition


#def Addition(No1,No2):
#    Ans = No1 + No2
#    return Ans

Addition = lambda No1,No2: No1 + No2


def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: ")) 

    Ans = Addition(No1,No2)   

    print("Addition is :", Ans)

if __name__ == "__main__":
    main()    