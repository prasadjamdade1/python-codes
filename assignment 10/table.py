def table(value):
    for i in range(1,11,1):
        print(value*i)

def main():
    no=int(input("Enter number : "))
    table(no)

if __name__=="__main__":
    main()