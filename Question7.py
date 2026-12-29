# Write a lambda function which accepts one number and returns True if divisible by 5


#def Number(No):
#    if No % 5 == 0:
#        return True
#    else:
#        return False

Number = lambda No: True if No % 5 == 0 else False 

def main():
    No = int(input("Enter a number: "))

    Ans = Number(No)

    print("If number is divisible by 5: ", Ans)

if __name__ == "__main__":
    main()    

