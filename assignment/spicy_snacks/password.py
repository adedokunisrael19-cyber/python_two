"""take in the password 
check the length of the pass
set the condition
Greater that 6 character but
less than or equal to 10 ⇒ Medium
Less than 6 ⇒ Weak
Greater than 10 ⇒ Strong
Lessa than 1 ⇒ is invalid
 """

password = input("what is your password:")
length = len(password)
if (length > 6 and length <= 10):
	print("Medium")
elif(length < 6):
	print("Weak")

elif(length > 10):
	print("Strong")

elif(length < 1):
	print("invalid")

