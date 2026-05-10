num_one = int(input("what is your num:"))
num_two = int(input("what is your num:"))
operator = input("what is the operator")

if (operator == "+"):
	print(f" the answerr will be :{num_one} + {num_two} =", num_one + num_two)
elif (operator == "-"):
	print(f" the answerr will be :{num_one} - {num_two} =", num_one -num_two)
elif (operator == "/"):
	print(f" the answerr will be :{num_one} / {num_two} =", num_one / num_two)
elif (operator == "*"):
	print(f" the answerr will be :{num_one} - {num_two} =", num_one * num_two)