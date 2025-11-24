def is_pronic(n: int) -> bool:
    """Return True if n is a pronic number (k * (k + 1) == n for some integer k >= 0)."""
    if not isinstance(n, int) or n < 0:
        return False
    k = int(n**0.5)
    for candidate in (k - 1, k, k + 1):
        if candidate >= 0 and candidate * (candidate + 1) == n:
            return True
    return False

print(is_pronic(6))
print(is_pronic(10))