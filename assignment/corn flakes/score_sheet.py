total_student = 15
pass_mark = 45
for i in range (1, total_student+1):
	score = int(input("what is the score: "))
	if (score>= 45):
		print("pass")
	else:
		print("failed")
