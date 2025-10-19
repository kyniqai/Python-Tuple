# Title: Tuple with Mutable Elements
# Purpose: Demonstrate that while tuples are immutable, they can contain mutable elements.
# This file shows how modifying a mutable element inside a tuple affects the tuple.

# Create a tuple with a list as one of its elements
mutable_inside_tuple = (1, 2, [3, 4])  # tuple containing a mutable list

# Modify the list inside the tuple
mutable_inside_tuple[2].append(5)  # modify the mutable list element

# Print the tuple to show the change
print("Tuple with mutable element:", mutable_inside_tuple)  # output: (1, 2, [3, 4, 5])