#conditional statements
def add(a, b):
  return a + b
def sub(a, b):
  return a - b
def mul(a, b):
  return a * b
def div(a, b):
  return a / b if b != 0 else "Cannot divide by zero"
print("1.Add 2.Subtract 3.Multiply 4.Divide")
ch = int(input("Enter choice: "))
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if ch == 1:
   print(add(a, b))
elif ch == 2:
   print(sub(a, b))
elif ch == 3:
   print(mul(a, b))
elif ch == 4:
  print(div(a, b))
else:
  print("Invalid choice")