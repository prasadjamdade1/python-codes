def even(value):
    
    for i in range(2,value+1,2):
        print(i)
def main():
    no=int(input("Enter number : "))
    even(no)
if __name__=="__main__":
    main()