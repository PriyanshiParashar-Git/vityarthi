def factorialn(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorialn(n-1)

# Example:
print(factorialn(5))  # Output: 120
