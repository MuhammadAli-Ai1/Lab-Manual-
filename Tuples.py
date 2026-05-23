#The defining characteristic of a tuple is that it is Immutable. This means that once a tuple is 
# created, you cannot change, add, or remove items from it. It is essentially a "read-only" list.
# --- TUPLE PRACTICE ---

# 1. Creation
# A tuple usually stores related data (like a record)
coordinates = (10.5, 20.8, 33.1)
colors = ("red", "green", "blue", "red") # Duplicates allowed

# 2. Accessing Items (Indexing)
print(f"X-Coordinate: {coordinates[0]}")
print(f"Last Color: {colors[-1]}")

# 3. Tuple Unpacking (Assigning values to variables)
x, y, z = coordinates
print(f"Unpacked: x={x}, y={y}, z={z}")

# 4. Immutability Check
try:
    colors[0] = "yellow" # This will cause an error
except TypeError:
    print("Error: You cannot change items in a tuple!")

# 5. Useful Methods
print(f"Count of 'red': {colors.count('red')}")
print(f"Index of 'green': {colors.index('green')}")



thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)

# A tuple storing coordinates (cannot be changed)
coordinates = (10.5, 20.8, 33.1)

# A tuple with mixed data
profile = ("Alice", 25, "Engineer")

# Accessing data
print(profile[0])  # Output: Alice

#Mathematical Operations 
# Sets in Python are designed to perform mathematical set operations easily.

#Union (|): Combines items from two sets (all unique items).

#Intersection (&): Finds items that exist in both sets.

#Difference (-): Finds items that are in the first set but not the second.