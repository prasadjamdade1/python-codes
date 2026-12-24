def naturalno(value):
    sum=0
    for i in range(1,value+1,1):
        sum=sum+i
    return sum
def main():
    no=int(input("Enter number to sum : "))
    
    print("Sum : ",naturalno(no))

if __name__=="__main__":
    main()