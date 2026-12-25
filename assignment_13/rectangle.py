def rct(l,w):
    return l*w


def main():
    length=float(input("Enter length of reactangle :"))
    width=float(input("Enter width of reactangle :"))
    print("Area of rectangle is :", rct(length,width))

if __name__ == "__main__":
    main()