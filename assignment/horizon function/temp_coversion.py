
	 
def check_temperature(temp, unit, threshold=0):
	if unit = "c"):
		 conversion =  (temp -32) *5 / 9) 
		if conve
	elif(unit == "f"):
		conversion = (temp *9/5) +32
	if coverted >= threshold:
		return "heat alert"
	else:
		return "cold advisory"


for celsius in range(0, 101):
    fahrenheit_value = Fahrenheit(celsius)
    print(f"{fahrenheit_value:.2f}")