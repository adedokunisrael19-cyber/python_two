"""receive the input
check the following conditions
Divisible by 4
BUT not by 100 
UNLESS also by 400"""
year =int( input("what is the year:"))
if(year % 4 == 0 and year % 100 != 0) or(year % 400 == 0 ):
	print("leap year") 
else: 
	print("not a leap year")