# Write a lambda function which accepts one number and return cube of that number


#def Cube(No):
#    return No ** 3


Cube = lambda No: No ** 3

def main():
    No = int(input("Enter a number: "))
    Ans = Cube(No)
    print("Cube is: ", Ans)

if __name__ == "__main__":
    main()    