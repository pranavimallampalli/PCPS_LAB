# Power of a Number Using Recursive and Iterative Approaches
# Recursive approach
def power_recursive(base, exp):
    if exp == 0:
        return 1
    return base * power_recursive(base, exp - 1)


# Iterative approach
def power_iterative(base, exp):
    result = 1
    for i in range(exp):
        result *= base
    return result


base = 2
exp = 3

print("Recursive:", power_recursive(base, exp))
print("Iterative:", power_iterative(base, exp))
