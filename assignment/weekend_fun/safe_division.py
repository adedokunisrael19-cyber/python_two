"""take the input of x
take the input of y
check if y is not equals zero 
then divide x by y
"""
x = int(input("type a number:" ))
y= int(input("type a number:" ))
if( y != 0):
	print(x/y)
elif( y == 0):
	print("cannot divide by zero")