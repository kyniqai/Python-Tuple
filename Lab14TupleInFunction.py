# Title: Passing a Tuple to a Function
# Purpose: Demonstrate how to pass a tuple as an argument to a function.
# This file shows a function that receives a tuple and processes its contents.

# Define a function that accepts a tuple and prints its elements
def process_tuple(data):
    # Loop through each element in the tuple and print it
    for item in data:
        print("Item:", item)  # print each item

# Create a tuple to pass to the function
data_tuple = (10, 20, 30)  # tuple with numeric values

# Call the function with the tuple
process_tuple(data_tuple)  # pass the tuple to the function