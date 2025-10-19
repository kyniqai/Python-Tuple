# Title: Converting a List to a Tuple and Vice Versa
# Purpose: Demonstrate converting a list to a tuple and converting a tuple back to a list.
# This file shows the conversion between lists and tuples.

# Define a list
sample_list = [10, 20, 30, 40]  # list creation

# Convert the list to a tuple
converted_tuple = tuple(sample_list)  # conversion to tuple

# Convert the tuple back to a list
converted_list = list(converted_tuple)  # conversion back to list

# Print the original list, tuple, and the new list
print("Original list:", sample_list)  # output: [10, 20, 30, 40]
print("Converted to tuple:", converted_tuple)  # output: (10, 20, 30, 40)
print("Converted back to list:", converted_list)  # output: [10, 20, 30, 40]