# Write a program which accepts one number and checks whether it is palindrome or not
# Input: 121
# Output: Palindrome

def CheckPalindrome(num):
    Reverse = ("")

    for x in num:
        Reverse = x + Reverse

    return num == Reverse


def main():
    No = input("Enter a number: ")

    Answer = CheckPalindrome(No)

    if Answer:
        print("Palindrome")
    else:
        print("Not Palindrome")


if __name__ == "__main__":
    main()