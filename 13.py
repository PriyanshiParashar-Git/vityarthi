def is_mersenne_prime(p):
    def is_prime(x):
        if x < 2:
            return False
        for i in range(2, int(x**0.5) + 1):
            if x % i == 0:
                return False
        return True

    if not is_prime(p):
        return False
    mersenne = 2 ** p - 1
    return is_prime(mersenne)

# Example:
# is_mersenne_prime(3) -> True (2^3-1=7 prime)
# is_mersenne_prime(4) -> False
