# Write a lambda function using filter() which accepts a list of numbers and returns the count of even numbers

#def Even(No):
#    return No % 2 == 0

Even = lambda No: No % 2 == 0    

def main():
    Data = [1, 2, 3, 4, 5, 6, 7, 8]

    print("Input Data: ", Data)

    FData = list(filter(Even, Data))

    print("Even numbers:", FData)

    print("Count of even numbers:", len(FData))

if __name__ == "__main__":
    main()
