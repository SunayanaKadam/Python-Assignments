# Write a program which accepts length and width of rectangle and print area

def Area(Length=10, Width=5):
    Result = None
    Result = Length * Width
    return Result


def main():
    Ans = Area()
    print(Ans)

    Ans = Area(20)
    print(Ans)

    Ans = Area(20, 7)
    print(Ans)


if __name__ == "__main__":
    main()
