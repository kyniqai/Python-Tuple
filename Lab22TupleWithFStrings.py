# Title: Using Tuples with f-Strings
# Purpose: Demonstrate how to format tuple elements using f-strings.
# This file shows constructing dynamic strings by embedding tuple values into f-strings.

# Create a tuple containing name and age
person = ("Alice", 30)  # tuple containing a string and an integer

# Use f-strings to format a message that includes tuple values
message = f"Name: {person[0]}, Age: {person[1]}"  # format string using tuple elements

# Print the formatted message
print("Formatted message:", message)  # output: "Name: Alice, Age: 30"