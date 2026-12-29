# Q6. Convert temperature from Celsius to Fahrenheit using a function

def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = celsius_to_fahrenheit(celsius)
print(str(celsius) + " Celsius =", str(fahrenheit) + " Fahrenheit")
