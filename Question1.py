# Write a lambda function using map() which accepts a list of numbers and return a list of squares of each number


#def Squares(No):
#    return No ** 2

Squares = lambda No: No ** 2

def main():
    Data = [1,2,3,4,5,6]

    print("Input Data: ", Data)

    MData = list(map(Squares, Data))

    print("Data after map :", MData)

if __name__ == "__main__":
    main()





