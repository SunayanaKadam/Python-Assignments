# Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements

from functools import reduce

#def Addition(A, B):
#    return A + B

Addition = lambda A, B: A + B

def main():
    Data = [1,2,3,4,5,6]

    print("Input data :", Data)

    RData = reduce(Addition, Data)
    
    print("Data after reduce: ", RData)

if __name__ == "__main__":
    main()    
