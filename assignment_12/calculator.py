def main():
    no1=int((input("Enter first no :")))
    no2=int((input("Enter second no :")))
    calculator(no1,no2)
    
def calculator(n1,n2):
    print("Addition of",n1,"and",n2,"=",n1+n2)
    print("Substraction of",n1,"and",n2,"=",n1-n2)
    print("multiplication of",n1,"and",n2,"=",n1*n2)
    print("Division of",n1,"and",n2,"=",n1/n2)


if __name__=="__main__":
    main()