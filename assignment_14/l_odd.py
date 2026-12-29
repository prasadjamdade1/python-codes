checkodd = lambda no : True if no%2==1 else False

def main():
    no=int(input("Enter number to check whether no is odd  :")) 
    if checkodd(no)==True:
        print("True")
    else:
        print("False")
if __name__=="__main__":
    main()