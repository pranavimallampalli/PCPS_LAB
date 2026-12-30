# convert celsius to fahrenheit
def celsius_to_fahrenheit(celsius):
   return(celsius*9/5) + 32
c = float(input("enter temperature in celsius: "))
print("The temperature in fahrenhiet is: ", celsius_to_fahrenheit(c))