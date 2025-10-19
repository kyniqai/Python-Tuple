# Title: Swapping Variables with Tuple Unpacking
# Purpose: Demonstrate swapping variable values using tuple unpacking.
# This file shows how Python supports elegant swapping of values without temporary variables.

# Define two variables
a = 100  # variable a
b = 200  # variable b

# Swap the values using tuple unpacking
a, b = b, a  # swap variables in one line

# Print the swapped values
print("Swapped values: a =", a, ", b =", b)  # output: a = 200, b = 100