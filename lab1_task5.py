#Program to convert celsius temperature to fahrenheit and vice versa
celcius_temp=int(input("Enter temperature in celcius :"))
fahrenheit_temp=int(input("Enter temperature in celcius :"))

celcius=(fahrenheit_temp-32)*(5/9)
fahrenheit=(9/5)*celcius_temp+32
print("Celcius Temperature",celcius,"C")
print("Fahrenheit Temperature",fahrenheit,"F")