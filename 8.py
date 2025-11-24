print("--- Automorphic Number Checker Examples ---")
def is_automorphic(n):
    square = n * n
    return str(square).endswith(str(n))
# Input 1: Automorphic number (5)
# Square: 25. Ends in 5. -> Automorphic
n1 = 5
output1 = is_automorphic(n1)
print(f"Input (n): {n1}")
print(f"Square: {n1*n1}")
print(f"Ends with {n1}? {output1}\n")

# Input 2: Automorphic number (76)
# Square: 5776. Ends in 76. -> Automorphic
n2 = 76
output2 = is_automorphic(n2)
print(f"Input (n): {n2}")
print(f"Square: {n2*n2}")
print(f"Ends with {n2}? {output2}\n")

# Input 3: Non-Automorphic number (14)
# Square: 196. Does NOT end in 14. -> Not Automorphic
n3 = 14
output3 = is_automorphic(n3)
print(f"Input (n): {n3}")
print(f"Square: {n3*n3}")
print(f"Ends with {n3}? {output3}\n")

# Input 4: Automorphic number (376)
# Square: 141376. Ends in 376. -> Automorphic
n4 = 376
output4 = is_automorphic(n4)
print(f"Input (n): {n4}")
print(f"Square: {n4*n4}")
print(f"Ends with {n4}? {output4}")