p1 = input("player1; pick an option between rock, papper and scissors")
p2 = input("player2; pick an option between rock, papper and scissors")
if(p1 == p2):
	print("Tie")
else
	if(p1 == "rock"):
		if(p2 == "rock"):
			print("player 1 wins")
		else:
			print("player 2 wins")
	elif(p1 == "paper"):
		if(p2 == "rock"):
			print("player 1 wins")
		else:
			print("player 2 wins")
	elif(p1 == "scissors"):
		if(p2 == "paper"):
			print("player 1 wins")
		else:
			print("player 2 wins")
	else:
		print(invalid, pick an option between rock, papper and scissors")
	
