total_bill = int(input("what is your total bill: " ))
is_member = input("are you a member? (yes/no)" )
if(total_bill >= 1000 and is_member== "yes"):
	print("take off 10%")
elif(total_bill >= 1000 and is_member== "no"):
	print("take off 5%")
else:
	print ("no discount")
