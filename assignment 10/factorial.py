def factorial(value):
    fact=1
    for i in range(value,1,-1):
        fact=fact*i
    return  fact
def main():
    no=int(input("Enter number : "))
    
    print("Factorial : ",factorial(no))

if __name__=="__main__":
    main()