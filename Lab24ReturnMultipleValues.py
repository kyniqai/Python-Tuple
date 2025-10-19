# Title: Returning Multiple Values from a Function
# Purpose: Demonstrate how to return multiple values from a function using a tuple.
# This file shows a function that returns several results packaged in a tuple.

# Define a function that calculates quotient and remainder
def divmod_tuple(a, b):
    # Return quotient and remainder as a tuple
    return divmod(a, b)  # built-in function divmod returns a tuple

# Call the function with example values
result = divmod_tuple(20, 3)  # division of 20 by 3

# Unpack the tuple result
quotient, remainder = result  # unpack the returned tuple

# Print the results
print("Quotient:", quotient)  # output: 6
print("Remainder:", remainder)  # output: 2