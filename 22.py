def primefactorsn(n):
    i = 2
    factors = []
    while i * i <= n:
        if n % i == 0:
            factors.append(i)
            n //= i
        else:
            i += 1
    if n > 1:
        factors.append(n)
    return factors

# Example:
print(primefactorsn(28))  # Output: [2, 2, 7]
print(primefactorsn(13))  # Output: [13]
