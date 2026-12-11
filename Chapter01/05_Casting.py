'''Casting in python is therefore done using constructor functions:

int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)
float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)
str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals'''

# integer

x = int(1)
y = int(3.5) # will be 3 instead
z = int(5.0) # will be 5 instead

print(x)
print(y)
print(z)

# float

x = float(1) # will be 1.0 instead
y = float(2.0) # will be 2.0
z = float(3.5) # will be 3.5

print(x)
print(y)
print(z)

# string

x = str("s1i=") # same
y = str(30)
z = str(3.0)

print(x)
print(y)
print(z)
