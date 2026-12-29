# Write a lambda function which accepts one number and return True if number is even otherwise False


#def Number(No):
#    if (No % 2 == 0):
#        return True
#    else:
#        return False

Number = lambda No: True if No % 2 == 0 else False
    
def main():
    No = int(input("Enter a number: "))

    Ans = Number(No)

    print("Is number even :", Ans)

if __name__ == "__main__":
    main()

