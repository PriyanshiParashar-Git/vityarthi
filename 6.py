def is_deficient(n):
    # Find sum of proper divisors (excluding n itself)
    div_sum = sum(i for i in range(1, n) if n % i == 0)
    if div_sum < n:
        return "Deficient"
    elif div_sum == n:
        return "Perfect"
    else:
        return "Abundant"

# Input 1: A deficient number (10)
n1 = 10
output1 = is_deficient(n1)
print(f"Input (n): {n1}")
print(f"Divisor Sum < n? {output1}")
print(f"1+2+5 = 8. 8 < 10 is {output1}.\n")

# Input 2: The smallest abundant number (12)
n2 = 12
output2 = is_deficient(n2)
print(f"Input (n): {n2}")
print(f"Divisor Sum < n? {output2}")
print(f"1+2+3+4+6 = 16. 16 > 12 is {output2}.\n")

# Input 3: A perfect number (28)
n3 = 28
output3 = is_deficient(n3)
print(f"Input (n): {n3}")
print(f"Divisor Sum < n? {output3}")
print(f"1+2+4+7+14 = 28. 28 = 28 is {output3}.\n")

# Input 4: A prime number (always deficient)
n4 = 17
output4 = is_deficient(n4)
print(f"Input (n): {n4}")
print(f"Divisor Sum < n? {output4}")
print(f"Proper divisors: 1. Sum: 1. (1 < 17) = {output4}.\n")