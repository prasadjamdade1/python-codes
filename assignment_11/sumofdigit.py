def main():
    no=int(input("Enter number to print sum of digits :"))
    print("Sum is : ",sumofdigit(no))
def sumofdigit(no):
    sum=0
    while no>0:
        a=no%10
        sum=sum+a
        no=no//10
    return sum   
    
if __name__=="__main__":
    main()