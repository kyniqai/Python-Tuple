# Title: Tuple Immutability
# Purpose: Demonstrate that tuples are immutable.
# This file shows that attempting to modify a tuple raises an error.

# Create a tuple
immutable_tuple = (10, 20, 30)  # tuple creation

# Try to modify an element in the tuple (will raise an error)
try:
    immutable_tuple[0] = 100  # attempt to modify tuple element
except TypeError as e:
    print("Error:", e)  # output: TypeError indicating immutability

# Print the original tuple unchanged
print("Immutable tuple remains:", immutable_tuple)  # output: (10, 20, 30)