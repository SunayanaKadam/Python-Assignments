# Write a lambda function which accepts two number and return minimum number

#def MinimumNumber(No1,No2):
#    if (No1 < No2):
#        return No1
#    else:
#        return No2    

MinimumNumber = lambda No1,No2: No1 if No1 < No2 else No2 

def main():
    No1 = int(input("Enter first number: "))
    No2 = int(input("Enter second number: "))

    Ans = MinimumNumber(No1, No2)

    print("Minimum number is: ", Ans)

if __name__ == "__main__":
    main()    