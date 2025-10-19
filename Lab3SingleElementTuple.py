# Title: Single Element Tuple
# Purpose: Demonstrate how to create a tuple with a single element.
# This file shows the importance of the trailing comma for single element tuples.

# Incorrect way: Without trailing comma, it's just an expression in parentheses
not_a_tuple = (5)  # this is an integer, not a tuple

# Correct way: Single element tuple using a trailing comma
single_tuple = (5,)  # tuple with one element

# Print types to illustrate the difference
print("Type of not_a_tuple:", type(not_a_tuple))  # output: <class 'int'>
print("Type of single_tuple:", type(single_tuple))  # output: <class 'tuple'>