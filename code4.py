# Slicing in Python

text = "Python Programming"
print(text[0:6])      # Python
print(text[:6])       # Python
print(text[7:])       # Programming
print(text[::-1])     # gnimmargorP nohtyP

numbers = [10, 20, 30, 40, 50, 60]
print(numbers[1:5])   # [20, 30, 40, 50]
print(numbers[::2])   # [10, 30, 50]
print(numbers[::-1])  # [60, 50, 40, 30, 20, 10]
