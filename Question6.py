# Write a lambda function using reduce() which accepts list of numbers and returns the maximum element

from functools import reduce

#def Minimum(A, B):
#    if A < B:
#        return A
#    else: 
#        return B

Minimum = lambda A, B : A if A < B else B

def main():
    Data = [1, 10, 30, 5, 2, 70]

    print("Input Data: ", Data)

    RData = reduce(Minimum, Data)

    print("Minimum element: ", RData)

if __name__ == "__main__":
    main()
