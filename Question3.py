# Write a program which accepts one number and prints sum of digits.
# Input: 123
# Output: 6

def Summation(Values):
    Sum = 0
    
    for x in Values:
        Sum = Sum + x

    return Sum    
    
    print("Summation is : ", Summation)   



def main():
    Data = []


    Size = int(input("Enter number of elements: "))

    print("Please enter the elements: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Answer = Summation(Data)    

    print("Summation is :", Answer)

     
if __name__ == "__main__":
    main()
