# ...existing code...
def isperfectn(n: int) -> bool:
    """Return True if n is a perfect number (sum of proper divisors equals n)."""
    if not isinstance(n, int):
        raise TypeError("n must be an int")
    if n <= 1:
        return False

    import math
    total = 1
    root = math.isqrt(n)
    for i in range(2, root + 1):
        if n % i == 0:
            total += i
            j = n // i
            if j != i:
                total += j
        if total > n:
            return False
    return total == n

# Example:
print(isperfectn(6))
# ...existing code...
# filepath: c:\Users\Parashar\pythoncode.py\12.py
# ...existing code...
def isperfectn(n: int) -> bool:
    """Return True if n is a perfect number (sum of proper divisors equals n)."""
    if not isinstance(n, int):
        raise TypeError("n must be an int")
    if n <= 1:
        return False

    import math
    total = 1
    root = math.isqrt(n)
    for i in range(2, root + 1):
        if n % i == 0:
            total += i
            j = n // i
            if j != i:
                total += j
        if total > n:
            return False
    return total == n

# Example:
print(isperfectn(6))
# ...existing code...