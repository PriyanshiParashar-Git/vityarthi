def ispronicn(n):
    for i in range(int(n ** 0.5) + 1):
        if i * (i + 1) == n:
            return True
    return False

# Example:
print(ispronicn(6))  # Output: True
print(ispronicn(10)) # Output: False
