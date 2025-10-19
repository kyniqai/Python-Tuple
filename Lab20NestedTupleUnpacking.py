# Title: Advanced Nested Tuple Unpacking
# Purpose: Demonstrate unpacking of nested tuples with nested assignment.
# This file shows how to extract values from nested tuples using advanced unpacking.

# Define a nested tuple with multiple layers
nested = ((1, 2), (3, 4), (5, (6, 7)))  # nested tuple structure

# Unpack the nested tuple into variables, including nested unpacking
(a, b), (c, d), (e, (f, g)) = nested  # advanced unpacking

# Print the unpacked individual values
print("a:", a)  # output: 1
print("b:", b)  # output: 2
print("c:", c)  # output: 3
print("d:", d)  # output: 4
print("e:", e)  # output: 5
print("f:", f)  # output: 6
print("g:", g)  # output: 7