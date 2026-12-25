def main():
    no=int(input("Enter number to check prime or not :"))
    prime(no)
def prime(num):
    if num>1:
        for i in range(2,num):
            if num%i==0:
                print("Not prime")
                break
        else:
                print("prime")
    else:
            print("Not prime")
if __name__=="__main__":
    main()