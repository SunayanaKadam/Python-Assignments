# Write a program which accepts one number and checks whether it is perfect number or not
# Input: 6
# Output: Perfect Number

def CheckPerfect(num):
    Sum = 0

    for i in range(1, num):
        if num % i == 0:
            Sum = Sum + i

    if Sum == num:
        return True
    else:
        return False


def main():
    No = int(input("Enter a number: "))

    Answer = CheckPerfect(No)

    if Answer:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")


if __name__ == "__main__":
    main()
    