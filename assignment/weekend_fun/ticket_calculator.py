"""ask for the age

assign each range with the category
"""


age = int(input("what is your age: " ))
if(age <5):
	print("free")
elif(age>=5 and age<=12):
	print("$5")
elif(age>12 and age<=64):
	print("$12")
elif(age>65):
	print("$8")