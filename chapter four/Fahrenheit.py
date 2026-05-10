def Fahrenheit(celsius):
    return (9 / 5) * celsius + 32


print("Celsius   Fahrenheit")
print("----------------------")

for celsius in range(0, 101):
    fahrenheit_value = Fahrenheit(celsius)
    print(f"{celsius}\t{fahrenheit_value:.2f}")