# Sum of Digits
# Recursive approach
def sum_recursive(n):
    if n == 0:
        return 0
    return (n % 10) + sum_recursive(n // 10)

# Iterative approach
def sum_iterative(n):
    total = 0
    while n > 0:
        digit = n % 10
        total += digit
        n //= 10
    return total

num = 1234

print("Recursive:", sum_recursive(num))
print("Iterative:", sum_iterative(num))
