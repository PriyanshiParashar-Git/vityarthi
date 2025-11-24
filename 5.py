def isabundantn(n):
    divisors = [i for i in range(1, n) if n % i == 0]
    return sum(divisors) > n

# Example:
print(isabundantn(12))  # Output: True (divisors are 1,2,3,4,6)
print(isabundantn(15))  # Output: False
