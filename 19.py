def isharshadn(n):
    s = sum(int(d) for d in str(n))
    return n % s == 0

# Example:
print(isharshadn(18))  # Output: True
print(isharshadn(19))  # Output: False
