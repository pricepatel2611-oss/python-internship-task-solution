# Temperature Converter

# Take input from user
temp = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C for Celsius, F for Fahrenheit): ")

# Convert temperature
if unit.upper() == 'C':
    # Celsius to Fahrenheit
    converted = (temp * 9/5) + 32
    print(f"{temp}°C is equal to {converted:.2f}°F")

elif unit.upper() == 'F':
    # Fahrenheit to Celsius
    converted = (temp - 32) * 5/9
    print(f"{temp}°F is equal to {converted:.2f}°C")

else:
    print("Invalid unit! Please enter C or F.")
