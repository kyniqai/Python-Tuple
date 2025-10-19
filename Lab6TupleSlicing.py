# Title: Tuple Slicing
# Purpose: Demonstrate how to use slicing on a tuple.
# This file shows how to extract a sub-tuple using slice notation.

# Define a tuple with multiple elements
slicing_tuple = (10, 20, 30, 40, 50, 60)  # tuple of numbers

# Slice the tuple to get a sub-tuple from index 2 to 4
sub_tuple = slicing_tuple[2:5]  # slice from index 2 to 4

# Print the original and sliced tuple
print("Original tuple:", slicing_tuple)  # output: (10, 20, 30, 40, 50, 60)
print("Sliced tuple:", sub_tuple)  # output: (30, 40, 50)