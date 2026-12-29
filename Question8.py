# Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5

#def CheckDivision(No):
#    return No % 3 == 0 and No % 5 == 0

CheckDivision = lambda No: No % 3 == 0 and No % 5 == 0

def main():
    Data = [10, 25, 15, 60, 12, 8]

    print("Input Data: ", Data)

    FData = list(filter(CheckDivision, Data))

    print("Number divisible by 3 and 5 :", FData)

if __name__ == "__main__":
    main()    