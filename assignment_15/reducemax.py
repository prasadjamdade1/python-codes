from functools import reduce
maximum = lambda no1,no2 : max(no1,no2)
def main():
    data = list(map(int,input("Enter numbers : ").split()))
    rdata=reduce(maximum,data)
    print("max : ",rdata)

if __name__=="__main__":
    main()    