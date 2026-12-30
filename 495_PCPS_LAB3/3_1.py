# sum of digits of a number
def sum_of_digits(n):
    return sum(int(digit) for digit in str(n))
a = int(input("enter a number:"))
print("The sum of digits in a number is:", sum_of_digits(a))