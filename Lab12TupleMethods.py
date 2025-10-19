# Title: Tuple Methods (count and index)
# Purpose: Demonstrate the use of tuple methods count() and index().
# This file shows how to count elements and find their index within a tuple.

# Create a tuple with duplicate elements
method_tuple = (1, 2, 2, 3, 2, 4)  # tuple with duplicates

# Count the occurrences of the element 2
count_of_2 = method_tuple.count(2)  # count occurrences of 2

# Find the index of element 3
index_of_3 = method_tuple.index(3)  # get the index of value 3

# Print the results
print("Count of 2 in tuple:", count_of_2)  # output: 3
print("Index of 3 in tuple:", index_of_3)  # output: 3