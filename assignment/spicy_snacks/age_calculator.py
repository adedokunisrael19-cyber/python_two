"""collect the father's age between 1-80
collect the son's age between 1-80
validate that the age is between 1 and 80
Calculate the difference
Ensure the result is non-negative
Output the result
PRINT """


father_age= int(input("What\'s the father\'s age between 1 and 80:" ))
son_age= int(input("What is the son'\s age between 1 and 80:" ))
if (father_age or son_age > 1 or father_age or son_age>80) :
	print ("invalid age. Ages must be between 1 and 80.  ")
year_difference =  (father_age - (son_age * 2))
print(f"the last time the father is twice as old as the son is {year_difference} years")                 
if(year_difference <0):
	positive_difference = year_difference *-1                                                                                                                                                                                                                                                                                   