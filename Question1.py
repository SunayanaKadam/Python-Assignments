# Write a Lambda function which accepts one number and returns square of that number


#def square(No):
#    return No ** 2

square = lambda No: No ** 2

def main():
    No = int(input("Enter a number: "))
    Ans = square(No)
    print("Square is: ", Ans)

if __name__ == "__main__":
    main()