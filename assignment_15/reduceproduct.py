from functools import reduce
product = lambda n1,n2 : n1*n2
def main():
    data=list(map(int,input("Enter numbers : ").split()))
    rdata=reduce(product,data)
    print("product : ",rdata)

if __name__ == "__main__":
    main()