# Write a program which accepts one number and prints its factor
# Input: 12
# Output: 1 2 3 4 6 12

def Factors(num):
    Data = []

    for i in range(1, num + 1):
        if num % i == 0:
            Data.append(i)

    return Data


def main():
    No = int(input("Enter a number: "))

    Answer = Factors(No)

    print("Factors are:", Answer)


if __name__ == "__main__":
    main()