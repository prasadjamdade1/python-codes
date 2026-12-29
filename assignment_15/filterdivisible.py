divisible = lambda no : True if (no%3==0 and no%5==0) else False
def main():
    data=list(map(int,input("Enter numbers : ").split()))
    fdata=list(filter(divisible,data))
    print("divisible by 5 and 3 : ",fdata)

if __name__ == "__main__":
    main()