even = lambda no : True if no%2==0 else False
def main():
    data=list(map(int,input("enter numbers :").split()))
    print(data)
    fdata=list(filter(even,data))
    print("even numbers :",fdata)

if __name__=="__main__":
    main()    
