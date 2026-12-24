def main():
    no=int(input("Enter the number :"))
    
    if chk(no)==True:
       print("It is divisible")
    else:
       print("It is not divisible")
 

def chk(n):   
    if (n%3)==0 and (n%15)==0:
     return True


if __name__=="__main__":
    main()
