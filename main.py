tempec = float(input("Temperatura em Celsius: "))
tempecf = float(input("Temperatura em Fahrenheit: "))

tempcpf = (tempec * 1.8) + 32
tempfpc = (tempecf - 32) / 1.8

print(f"\nCelsius ({tempec}°C) para Fahrenheit = {tempcpf:.2f}°F")
print(f"Fahrenheit ({tempecf}°F) para Celsius = {tempfpc:.2f}°C")