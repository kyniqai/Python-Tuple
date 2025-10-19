# Title: Comparing Tuples (Lexicographical Ordering)
# Purpose: Demonstrate comparing tuples using lexicographical order.
# This file shows how tuple comparisons work element by element.

# Define two tuples for comparison
tuple_a = (1, 2, 3)  # first tuple
tuple_b = (1, 2, 4)  # second tuple, differs in the last element

# Compare the tuples using standard comparison operators
print("tuple_a == tuple_b:", tuple_a == tuple_b)  # output: False
print("tuple_a < tuple_b:", tuple_a < tuple_b)      # output: True since 3 < 4
print("tuple_a > tuple_b:", tuple_a > tuple_b)      # output: False

# Another example with different lengths
tuple_c = (1, 2)  # shorter tuple
tuple_d = (1, 2, 0)  # longer tuple
print("tuple_c < tuple_d:", tuple_c < tuple_d)  # output: True, as missing elements are treated accordingly