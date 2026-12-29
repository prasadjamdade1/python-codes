from functools import reduce

minimum = lambda n1,n2 : min(n1,n2)

def main():
    data = list(map(int,input("Enter numbers : ").split()))
    rdata= reduce(minimum,data)
    print("min is : ",rdata)

if __name__ =="__main__":
    main()
