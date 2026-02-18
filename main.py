print("Temperature Converter")
print("1. Celsius to Fahrenheit & Kelvin")
print("2. Fahrenheit to Celsius & Kelvin")
print("3. Kelvin to Celsius & Fahrenheit")

choice = int(input("Enter your choice (1/2/3): "))

if choice == 1:
    c = float(input("Enter temperature in Celsius: "))
    f = (c * 9/5) + 32
    k = c + 273.15
    print("Fahrenheit:", f)
    print("Kelvin:", k)

elif choice == 2:
    f = float(input("Enter temperature in Fahrenheit: "))
    c = (f - 32) * 5/9
    k = c + 273.15
    print("Celsius:", c)
    print("Kelvin:", k)

elif choice == 3:
    k = float(input("Enter temperature in Kelvin: "))
    c = k - 273.15
    f = (c * 9/5) + 32
    print("Celsius:", c)
    print("Fahrenheit:", f)

else:
    print("Invalid choice")
