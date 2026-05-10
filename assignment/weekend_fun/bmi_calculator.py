"""
ask for the weight
ask for the height
calculate bmi by dividing weight / exponential height
assign each range with the category
"""
height = int(input("what is your height: " ))
weight = int(input("what is your weight: " ))
bmi= weight/(height * height)

if(bmi <18):
	print("underweight")
elif(bmi>=18.5 and bmi<25):
	print("normal")
elif(bmi<=25 and bmi <30):
	print("overweight")
elif(bmi>=31):
	print("obese")