# Title: Nested Tuples
# Purpose: Demonstrate creating and accessing nested tuples.
# This file shows how tuples can contain other tuples, allowing nested data structures.

# Create a nested tuple with tuples inside
nested_tuple = ((1, 2), (3, 4), (5, 6))  # tuple with nested tuples

# Access an inner tuple and an element within it
inner_tuple = nested_tuple[1]  # get the second inner tuple
element_in_inner = inner_tuple[0]  # get the first element of that inner tuple

# Print the nested structure and accessed element
print("Nested tuple:", nested_tuple)  # output: ((1, 2), (3, 4), (5, 6))
print("Accessed element:", element_in_inner)  # output: 3