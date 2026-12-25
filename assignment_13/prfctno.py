def prfctno(n):
    sum=0
    for i in range(1,n+1):
        if n%i==0:
            sum=sum+i
    return sum            

def main():
    no=int(input("Enter no to check perfect or not :"))
    print(prfctno(no))

if __name__ == "__main__":
    main()