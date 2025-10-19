# Title: Returning a Tuple from a Function
# Purpose: Demonstrate how a function can return multiple values using a tuple.
# This file shows a function that returns a tuple and how to unpack its returned values.

# Define a function that returns multiple values as a tuple
def calculate_stats(numbers):
    # Calculate the minimum, maximum, and sum of the given numbers
    min_val = min(numbers)  # minimum value
    max_val = max(numbers)  # maximum value
    total = sum(numbers)    # sum of values
    return (min_val, max_val, total)  # return as a tuple

# A tuple of numbers to analyze
numbers = (5, 10, 15, 20)

# Call the function and unpack the returned tuple
minimum, maximum, total_value = calculate_stats(numbers)  # unpack tuple

# Print the results
print("Minimum:", minimum)  # output: 5
print("Maximum:", maximum)  # output: 20
print("Total:", total_value)  # output: 50