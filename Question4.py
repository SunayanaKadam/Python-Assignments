# Write a program which accepts one number and print that many numbers starting from 1
# Input: 5
# Output: 1 2 3 4 5

def main():
    Data = []


    Size = int(input("Enter number of elements: "))

    print("Please enter the elements: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    print("User entered data: ", Data)



if __name__ == "__main__":
    main()



