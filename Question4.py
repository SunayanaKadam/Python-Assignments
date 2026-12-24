# Write a program which accepts one number and print reverse of the number
# Input: 123
# Output: 321

def ReverseNumber(num):
    Reverse = ("")

    for x in str(num):
        Reverse = x + Reverse

    return Reverse


def main():
    No = input("Enter a number: ")

    Answer = ReverseNumber(No)

    print("Reverse of the number:", Answer)


if __name__ == "__main__":
    main()