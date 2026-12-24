def odd(value):
    
    for i in range(1,value+1,2):
        print(i)
def main():
    no=int(input("Enter number : "))
    odd(no)
if __name__=="__main__":
    main()