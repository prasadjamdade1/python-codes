
def marks(m):
    if((m>=75) and (m<=100)):
        print("Distinction")
    elif((m>=60)and (m<75)):
        print("First class")
    elif((m>=50)and (m<60)):
        print("Second class")
    else: print("Fail") 
def main():
    mark=int(input("Enter marks:"))
    marks(mark)
if __name__ == "__main__":
    main()