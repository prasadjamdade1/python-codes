def main():
    no=int((input("Enter no :")))
    fact(no)
def fact(n):
    for i in range(1,n+1,):
        if n%i==0:
            print(i)    
if __name__=="__main__":
    main()