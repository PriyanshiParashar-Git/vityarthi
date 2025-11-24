def fibonnacin(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

# Example:
print(fibonnacin(7))  # Output: 13 (sequence: 0,1,1,2,3,5,8,13)
