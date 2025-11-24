def isautomorphicn(n):
    return str(n ** 2).endswith(str(n))

# Example:
print(isautomorphicn(25))  # Output: True
print(isautomorphicn(13))  # Output: False
