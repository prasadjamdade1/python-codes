from functools import reduce
add = lambda no1,no2 : no1+no2
def main():
    data=list(map(int,input("enter numbers :").split()))
    rdata=reduce(add,data)
    print("addition :",rdata)

if __name__=="__main__":
    main()    