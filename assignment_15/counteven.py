def counteven(no):
    count=0
    for no in range(len(no)+1):
     if no%2==0 :
        count=count+1
    return count    
def main():
    data=list(map(int,input("Enter numbers : ").split()))
    print("count of even nos are  :",counteven(data))
if __name__=="__main__":
    main()