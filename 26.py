def isarmstrongn(n):
    digits = [int(d) for d in str(n)]
    power = len(digits)
    return n == sum(d ** power for d in digits)

# Example:
print(isarmstrongn(153))  # Output: True
print(isarmstrongn(123))  # Output: False
