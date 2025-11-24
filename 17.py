def digitalrootn(n):
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n

# Example:
print(digitalrootn(9875))  # Output: 2
