def sumofproperdivisorsn(n):
    return sum(i for i in range(1, n) if n % i == 0)

# Example:
print(sumofproperdivisorsn(12))  # Output: 16
print(sumofproperdivisorsn(15))  # Output: 9
