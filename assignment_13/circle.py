def circle(r):
    area=3.14 * (r*r)
    return area

def main():
    radius=float(input("Enter radius of circle :"))
    print("Area of circle is :", circle(radius))

if __name__ == "__main__":
    main()