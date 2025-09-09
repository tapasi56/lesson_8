#using curly brackets
my_set = {1,2,3,4}

#using set() function
my_set2 = ([1,2,3,4])

print(my_set)
print(my_set2)

s = {1,2,2,3}

print(s)

s.add(4)     #add elements
print(s)

s.remove(2)     # Remove element (error if not found)
#s.remove(5)
s.discard(10)   # Remove element (no error if not found)

s.clear()       # Removes all elements
print(s)

a = {1,2,3}
b = {3,4,5}

# Union (all elements)
print(a | b)

# Intersection (common elements)
print(a & b)

# Difference (elements in a not b)
print(a - b)

print(b - a)

# Symetric difference (elements in either, but not both)
print(a ^ b)