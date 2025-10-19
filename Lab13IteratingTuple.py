# Title: Iterating Through a Tuple
# Purpose: Demonstrate different ways to iterate over a tuple.
# This file shows both a for-loop iteration and an enumeration of tuple elements.

# Create a tuple of strings
iter_tuple = ("Python", "Java", "C++")  # tuple containing programming languages

# Iterate using a simple for loop
for language in iter_tuple:  # iterate over each element
    print("Language:", language)  # print each language

# Iterate using enumerate to get index and value
for index, language in enumerate(iter_tuple):  # enumerate provides index and value
    print("Index:", index, "Language:", language)  # print index and language