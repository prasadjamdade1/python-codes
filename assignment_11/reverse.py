def main():
    number=int(input("Enter number to reverse :"))
    print(reverse(number))
def reverse(no):
    rev=0
    digit=0
    while no>0:
        digit=no%10
        rev=rev*10+digit
        no=no//10
    return rev
    
if __name__=="__main__":
    main()