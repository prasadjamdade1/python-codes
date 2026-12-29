odd = lambda no : True if no%2==1 else False
def main():
    data=list(map(int,input("enter numbers :").split()))
    print(data)
    fdata=list(filter(odd,data))
    print("odd numbers :",fdata)

if __name__=="__main__":
    main()    