# Write a lambda function which accepts two number and return maximum number


#def MaximumNumber(No1,No2):
#    if (No1 > No2):
#        return No1
#    else:
#        return No2    

MaximumNumber = lambda No1,No2: No1 if No1 > No2 else No2 

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Ans = MaximumNumber(No1, No2)

    print("Maximum number is: ", Ans)

if __name__ == "__main__":
    main()    