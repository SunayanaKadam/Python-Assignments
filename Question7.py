# Write a lambda function using filter() which accepts a list of string and returns a list of strings having length greater than 5

#def CheckLength(Name):
#    return len(Name) > 5

CheckLength = lambda Name: len(Name) > 5

def main():
    Data = ["Rahul", "Jai", "Ram", "Samruddhi", "Samadhan", "Jui"]

    print("Input data:", Data)

    FData = list(filter(CheckLength, Data))

    print("Data after filter:", FData)


if __name__ == "__main__":
    main()


