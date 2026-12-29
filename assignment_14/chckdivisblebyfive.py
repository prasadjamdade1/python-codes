chckdivisblebyfive = lambda no : True if no%5==0 else False

def main():
    no=int(input("Enter number to check if divisible by five  :")) 
    if chckdivisblebyfive(no)==True:
        print("True")
    else:
        print("False")
if __name__=="__main__":
    main()