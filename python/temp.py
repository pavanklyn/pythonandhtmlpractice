#celcius to fahrenheit
celcius = float(input("Enter the value:  "))
fahrenheit = (celcius * 9/5) + 32
print(f"{celcius} degree celcius is converted to {fahrenheit} degree fahrenheit")
#convert fahrenheit to celcius
fahrenheit = float(input("Enter the value:  "))
celcius = (fahrenheit - 32) * 5/9
print(f"{fahrenheit} degree fahrenheit is converted to {celcius} degree celcius")