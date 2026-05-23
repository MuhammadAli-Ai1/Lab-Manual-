#In Python, a Set is a built-in data structure used to store an unordered collection of unique items.
# --- SET PRACTICE ---

# 1. Creation (Removing Duplicates)
raw_data = [1, 2, 2, 3, 4, 4, 4, 5]
unique_numbers = set(raw_data)
print(f"Unique Numbers: {unique_numbers}") 
# Output will be {1, 2, 3, 4, 5}

# 2. Adding and Removing
unique_numbers.add(6)      # Add one item
unique_numbers.remove(1)   # Remove specific item
print(f"Updated Set: {unique_numbers}")

# 3. Mathematical Operations
set_a = {"Apple", "Banana", "Cherry"}
set_b = {"Google", "Microsoft", "Apple"}

# Union (Combine both, no duplicates)
print(f"Union: {set_a.union(set_b)}") # or set_a | set_b

# Intersection (What is common?)
print(f"Intersection: {set_a.intersection(set_b)}") # or set_a & set_b

# Difference (What is in A but NOT in B?)
print(f"Difference: {set_a.difference(set_b)}") # or set_a - set_b



# unique_numbers = set(number_list)
# print(unique_numbers) 

# A= {"wake up", " eat breakfast", "c++", "go to work"}\
# #print(todo[0])
# B = {"python", "python", "c++"}
# union = A|B                                                                
# print(union)
# intersection = A & B
# print(intersection)
# diffrerence = A - B
# print(diffrerence)

n1 = int(input("enter number of elements in first set: "))
set1 = set()

for i in range(n1):
    element = input("enter elements: ")
    set1.add(element)

n2 = int(input("enter number of elements in second set: "))
set2 = set()

for i in range(n2):
    element= input("enter elements: ")
    set2.add(element)

print(set1)
print(set2)

#Mathematical Operations 
# Sets in Python are designed to perform mathematical set operations easily.

#Union (|): Combines items from two sets (all unique items).

#Intersection (&): Finds items that exist in both sets.

#Difference (-): Finds items that are in the first set but not the second.