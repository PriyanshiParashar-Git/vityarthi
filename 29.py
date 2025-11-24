def meanofdigitsn(n):
    digits = [int(d) for d in str(n)]
    return sum(digits) / len(digits)

# Example:
print(meanofdigitsn(1234))  # Output: 2.5
