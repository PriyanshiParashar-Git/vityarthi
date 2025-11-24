def isperfectn(n):
    divisors = [i for i in range(1, n) if n % i == 0]
    return sum(divisors) == n

# Example:
print(isperfectn(6))   # Output: True (1+2+3=6)
print(isperfectn(10))  # Output: False
