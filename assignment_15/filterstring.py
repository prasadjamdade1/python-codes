length = lambda txt : True if len(txt)>5 else False
def main():
    data=list(input("Enter strings :").split())
    fdata = list(filter(length,data))
    print(fdata)

if __name__=="__main__":
    main()