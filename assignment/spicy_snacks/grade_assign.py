"""take in the input
calculate the average of the score
assign a grade
print the grade"""

score_one = int(input("what is your score:"))
score_two = int(input("what is your score:"))
score_three = int(input("what is your score:"))

average_score = (score_one + score_two + score_three)/3

if (average_score>= 90 and average_score<= 100):
	print("A")
elif(average_score>= 80 and average_score< 90):
	print("B")

elif(average_score>= 70 and average_score< 80):
	print("C")

elif(average_score>= 60 and average_score< 70):
	print("D")

elif(average_score< 60):
	print("F")