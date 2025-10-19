# Title: Multiple Assignments with Tuple Packing
# Purpose: Demonstrate using tuples for multiple assignments in one statement.
# This file shows how Python allows packing and unpacking values with tuples for multiple assignments.

# Pack multiple values into a tuple
packed_tuple = 10, 20, 30  # tuple packing without parentheses

# Unpack the tuple into separate variables
x, y, z = packed_tuple  # tuple unpacking for multiple assignments

# Print the values assigned to each variable
print("x:", x)  # output: 10
print("y:", y)  # output: 20
print("z:", z)  # output: 30