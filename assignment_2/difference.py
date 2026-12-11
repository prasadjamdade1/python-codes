a=10
b=10
#when we assign the same integer value to variables then the 
#both variables generally refer to the same integer object
#therefore their memory location is same.
a=[10]
b=[10]
print(id(a))
print(id(b))
#when we two separate lists,python create two different list objects 
#therefore their memory location is different.