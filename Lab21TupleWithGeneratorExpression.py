# Title: Tuple with Generator Expression
# Purpose: Demonstrate how to use a generator expression to create a tuple.
# This file shows converting a generator expression to a tuple.

# Create a generator expression to filter even numbers
even_numbers_generator = (x for x in range(10) if x % 2 == 0)  # generator expression

# Convert the generator expression to a tuple
even_numbers_tuple = tuple(even_numbers_generator)  # conversion to tuple

# Print the resulting tuple
print("Tuple from generator expression:", even_numbers_tuple)  # output: (0, 2, 4, 6, 8)