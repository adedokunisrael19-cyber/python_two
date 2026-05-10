def is_palindrome_and_prime(number):
	original = number
	reversed = 0
	temp_num = number
	while temp_num>0:
		digit = temp_num % 10
		reversed = (reversed * 10) + digit 
		temp_num = temp_num // 10
	if (original != reversed):
		return False

	for index in range(2, (number//2) +1):
		if (number % index == 0):
			return False
	return True
test_num = 131
if is_palindrome_and_prime(test_num):
    print(f"{test_num} is both a palindrome and a prime!")
else:
    print(f"{test_num} is not both.")