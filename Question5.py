# Write a program which accepts one number and prints that many numbers in reverse order
# Input: 5
# Output: 5 4 3 2 1 

def ReverseNumbers(num):
    Data = []

    for i in range(num, 0, -1):
        Data.append(i)

    return Data


def main():
    No = int(input("Enter a number: "))

    Answer = ReverseNumbers(No)

    print(*Answer)


if __name__ == "__main__":
    main()

