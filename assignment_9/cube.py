def main():
    no=int(input("Enter number:"))
    ans= cube(no)
    print("Square is : ",ans)
def cube(value):
    return value*value*value
if __name__=="__main__":
    main()
