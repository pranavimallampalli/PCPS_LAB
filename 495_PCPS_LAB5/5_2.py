#Fibonacci Series Using Recursive and Iterative Approaches
# Recursive approach
def fibonacci_recursive(n):
    if n <= 1:
        return n
    return fibonacci_recursive(n-1) + fibonacci_recursive(n-2)

# Iterative approach
def fibonacci_iterative(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b

n = 6

print("Recursive:")
for i in range(n):
    print(fibonacci_recursive(i), end=" ")

print("\nIterative:")
fibonacci_iterative(n)
