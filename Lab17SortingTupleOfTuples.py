# Title: Sorting a Tuple of Tuples
# Purpose: Demonstrate how to sort tuples when they are nested.
# This file shows sorting a tuple of tuples based on the first element of each inner tuple.

# Create a tuple of tuples
nested_tuples = ((3, "C"), (1, "A"), (2, "B"))  # unsorted nested tuples

# Sort the nested tuples by the first element
sorted_tuples = tuple(sorted(nested_tuples, key=lambda x: x[0]))  # sorting and converting back to tuple

# Print the unsorted and sorted tuples
print("Unsorted nested tuple:", nested_tuples)  # output: ((3, "C"), (1, "A"), (2, "B"))
print("Sorted nested tuple:", sorted_tuples)  # output: ((1, "A"), (2, "B"), (3, "C"))