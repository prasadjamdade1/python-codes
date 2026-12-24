def main():
    no1=int(input("Enter no 1 : "))
    no2=int(input("Enter no 2 : "))
    chkgreater(no1,no2)

def chkgreater(value1,value2):
    if value1>value2:
        print(value1,"is greater.")
    else :
        print(value2,"is greater.")

if __name__=="__main__":
    main()