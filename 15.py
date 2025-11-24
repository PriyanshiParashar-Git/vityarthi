def ispalindromen(n):
    return str(n) == str(n)[::-1]

# Example:
print(ispalindromen(121))  # Output: True
print(ispalindromen(123))  # Output: False
