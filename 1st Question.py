# Write a program which accepts one character and checks whether it is vowel or consonant
# Input: a
# Output: Vowel

def CheckVowel(Char):
    if Char in "aeiouAEIOU":
        return True
    else:
        return False


def main():
    No = input("Enter a character: ")

    Answer = CheckVowel(No)

    if Answer:
        print("Vowel")
    else:
        print("Consonant")


if __name__ == "__main__":
    main()

    
