# Write a program which accepts one number and prints binary equivalet.

def Binary(num):
    Result = ("")

    while num > 0:
        Rem = num % 2
        Result = str(Rem) + Result
        num = num // 2

    return Result


def main():
    No = int(input("Enter a number: "))

    Answer = Binary(No)

    print("Binary equivalent:", Answer)


if __name__ == "__main__":
    main()
    

