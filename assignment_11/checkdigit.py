def main():
    n=int(input("Enter number to check digits :"))
    print("Your given number is ",checkdigit(n),"digit")
def checkdigit(no):
    count=0
    while no>0:
        no=no//10
        count=count+1
    return count    
    
if __name__=="__main__":
    main()
