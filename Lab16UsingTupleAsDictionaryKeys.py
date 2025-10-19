# Title: Using Tuples as Dictionary Keys
# Purpose: Demonstrate how tuples can be used as keys in a dictionary.
# This file shows that tuples, being immutable, are suitable for dictionary keys.

# Create a dictionary with tuples as keys
tuple_key_dict = {
    (1, 2): "Point A",  # key is a tuple
    (3, 4): "Point B"   # another tuple key
}

# Access the dictionary using a tuple key
value_at_key = tuple_key_dict[(1, 2)]  # access the value for key (1, 2)

# Print the dictionary and the accessed value
print("Dictionary:", tuple_key_dict)  # output the entire dictionary
print("Value for (1,2):", value_at_key)  # output: "Point A"