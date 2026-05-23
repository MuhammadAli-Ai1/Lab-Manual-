#In Python, a Dictionary is a built-in data structure used to store collections of data in 
#Key-Value pairs. Unlike a list, which indexes items by numbers (0, 1, 2...), a dictionary 
#indexes items by unique Keys (names, IDs, etc.).
# --- DICTIONARY PRACTICE ---

# 1. Creation
student = {
    "name": "Sarah",
    "age": 22,
    "courses": ["Math", "Physics"], # Value can be a list
    "graduated": False
}

# 2. Accessing Data
print(f"Student Name: {student['name']}")
print(f"First Course: {student['courses'][0]}")

# Safe Access (prevents crash if key is missing)
print(f"GPA: {student.get('gpa', 'Not Available')}")

# 3. Modifying Data
student["age"] = 23           # Change existing value
student["city"] = "New York"  # Add new Key-Value pair
print(f"Updated Profile: {student}")

# 4. Looping through Dictionary
print("\n--- Student Details ---")
for key, value in student.items():
    print(f"{key}: {value}")

# 5. Removing Data
student.pop("graduated") # Removes the key 'graduated'


#My practice
d= {"Name":"Ali", 
    "Class":3, 
    "Section": "3A", 
    "Subject": "Programming AI", 
    "Semester":"3rd",
    }
print(d.keys())
print(d.values())
print(d.items())
#d["Name"] = "Ahmed"
#d["Semester"] = "2nd"
#del d["Subject"]
for i in d:
    #print(d)
    print (f"{i}:{d[i]}")   #looping over key
#c= d.pop("Class")
#print(c)
#print(d["Name"])
#print("Semester:", d["Semester"])
#print(d.get("Name"))        #for safe access
#print(d.get("degree"))
