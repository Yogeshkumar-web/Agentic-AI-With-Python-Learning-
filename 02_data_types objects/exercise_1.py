# Data Types (Object), Mutability and Immutability in Python

# python mein sab kuchh object hota hai.

# har object ke pass hota hai: 
# 1. Value -> andar kya value hai
# 2. Type -> kis category ka hai
# 3. Identity (address)  -> memomy mein kahan save hai

num = 10

# value - 10
# type - int
# identity - memory address (hidden)

# Data Types in Python

# 1. int (Integer) 
age = 25
marks = 85
temp = -5

# 2. float (Decimal values)

price = 95.25
pi = 3.14

# 3. str (string)

name = "Yogesh kumar"
city = "Morabadab"

# 4. boolean

is_logged_in = True
is_admin = False

# 5. list

numbers = [1, 2, 3]

# 6. tuple

points = (10, 20)

# 7. dict

student = {
    "name" : "Gaurav",
    "age": 18
}

# Mutability vs Immutability

# Mutability : Object change ho sakta hai ya nahin

## Immutable types 
# 1. int
# 2. float
# 3. str
# 4. boolean
# 5. tuple

## Mutable types
# 1. list
# 2. dict
# 3. set


# Reference Concepts

a = [1, 2, 3]
b = a

b[0] = 0

print(f"b : {b}")

print(f"id of a : {id(a)}")
print(f"id of b : {id(b)}")

