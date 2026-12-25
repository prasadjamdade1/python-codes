def reverse(no):
    rev=0
    digit=0
    while no>0:
        digit=no%10
        rev=rev*10+digit
        no=no//10
    return rev
def main():
    number=int(input("Enter number :"))
    reversedno=(reverse(number))
    if reversedno==number:
          print("It is palindrome")
    else:
         print("It is not palindrome")          
if __name__=="__main__":
    main()