def isdeficientn(n):
    divisors = [i for i in range(1, n) if n % i == 0]
    return sum(divisors) < n

# Example:
print(isdeficientn(8))  # Output: True
print(isdeficientn(12)) # Output: False
