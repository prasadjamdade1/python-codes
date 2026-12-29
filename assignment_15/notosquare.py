square = lambda no : no*no
def main():
    data=list(map(int,input("enter numbers :").split()))
    print(data)
    slist=map(square,data)
    print(slist)

if __name__=="__main__":
    main()    