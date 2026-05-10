x = int(input("what is the number " ))
y = int(input("what is the number " ))
if (x>0 and y >0):
	print("Q1")
elif(x<0 and y>0):
	print("Q2")
elif(x<0 and y<0):
	print("Q3")
elif(x>0 and y<0):
	print("Q4")
elif(x==0 and y==0):
	print("origin")
elif(x!=0 and y==0):
	print("X-axis")
elif(x==0 and y!=0):
	print("Y-axis")