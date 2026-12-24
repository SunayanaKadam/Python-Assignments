# Write a program which accepts one number and print count of digits in that number
# Input: 7521
# Output: 4

def CountDigits(num):
    count = 0

    for x in str(abs(num)):
        count = count + 1

    return count


def main():
    No = int(input("Enter a number: "))

    Answer = CountDigits(No)

    print("Count of digits:", Answer)


if __name__ == "__main__":
    main()