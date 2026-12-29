# Write a lambda function using reduce() which accepts a list of numbers and return the product of all elements

from functools import reduce

#def Product(A, B):
#    return A * B

Product = lambda A, B: A * B

def main():
    Data = [1, 2, 3, 4, 5, 6]

    print("Input Data: ", Data)

    RData = reduce(Product, Data)

    print("Product of all elements: ", RData)

if __name__ == "__main__":
    main()    
