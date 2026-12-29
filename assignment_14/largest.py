def largest(no1,no2,no3):
    if(no1>no2 and no1>no3):
        return no1
    elif(no2>no1 and no2>no3):
        return no2
    else:
        return no3
def main():
    n1=int(input("Enter no1 :")) 
    n2=int(input("Enter no2 :")) 
    n3=int(input("Enter no3 :")) 
    print("Largest value is :",largest(n1,n2,n3))
if __name__=="__main__":
    main()