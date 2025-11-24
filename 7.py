print("--- Harshad Number Checker Examples ---")
def is_harshad(n):
    digit_sum = sum(int(d) for d in str(n))
    return n % digit_sum == 0
# Input 1: Harshad number (18)
# Sum of digits: 1 + 8 = 9. 18 is divisible by 9 (18 / 9 = 2). -> Harshad
n1 = 18
output1 = is_harshad(n1)
print(f"Input (n): {n1}")
print(f"Is divisible by sum of digits? {output1}")
print(f"1+8=9. 18 % 9 = 0. Result: {output1}.\n")

# Input 2: Non-Harshad number (14)
# Sum of digits: 1 + 4 = 5. 14 is NOT divisible by 5. -> Not Harshad
n2 = 14
output2 = is_harshad(n2)
print(f"Input (n): {n2}")
print(f"Is divisible by sum of digits? {output2}")
print(f"1+4=5. 14 % 5 = 4. Result: {output2}.\n")

# Input 3: Harshad number (156)
# Sum of digits: 1 + 5 + 6 = 12. 156 is divisible by 12 (156 / 12 = 13). -> Harshad
n3 = 156
output3 = is_harshad(n3)
print(f"Input (n): {n3}")
print(f"Is divisible by sum of digits? {output3}")
print(f"1+5+6=12. 156 % 12 = 0. Result: {output3}.\n")

# Input 4: Single-digit number (always Harshad)
n4 = 7
# Sum of digits: 7. 7 is divisible by 7. -> Harshad
output4 = is_harshad(n4)
print(f"Input (n): {n4}")
print(f"Is divisible by sum of digits? {output4}")
print(f"Result: {output4}.")