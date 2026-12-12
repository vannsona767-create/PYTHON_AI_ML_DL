# Strings in python are surrounded by either single quotation marks, or double quotation marks.

# simple string

print("Hello, World")

# Assign String to a variable

string = "Sona"
print(string)

# Multiline Strings

string = "Hell guys! my name is Vann Sona. I am 19 years old. Now I  am a sophermorse in ITE"
print(string)

# Slicing String 

            # --> Get the characters from position(index) 1 to position(index) 6 (but not included--> will not print):
            # Note: The first character has index 0.
string = "vansona"
print(string[1:6]) # result is : avson
print(string[0:7]) # vannsona
print(string[0:6]) # vannson --> the last one will never printed

# Slice from the start 

    # from index[0]
string = "VANNSONA"
print(string[:5])   # VANNS
print(string[:8])   # VANNSONA

# Slice to the end

string = "VANNSONA"
print(string[0:])   # VANNSONA
print(string[1:])   # AVVSONA
print(string[3:])   # NSONA

# Negative Indexing

string = "VANNSONA"
print(string[-2:])  # NA
print(string[-1:])  # A
print(string[-3:])  # ONA

print(string[:2])   # VA
print(string[:-2])  # VANNSO
print(string[:-4])  # VANN

print(string[-5:-2]) # NSO
print(string[-3:-1]) # ON
print(string[-6:-3]) # NNS

# Modify String

string1 = "vannsona r   "
string2 = "VANNSONA"

print(string1.upper()) 
print(string2.lower())
    # The strip() method removes any whitespace from the beginning or the end:
print(string1.strip())

# Concatenate Strings

str1 = "Vann"
str2 = "Sona"
print(str1+ " "+str2)

# Format String

age = 100
txt = f"Hello guys! I am {age:.2f} years old"   # this is called placeholder
print(txt)

# Escape Character
    # \"Statement\"
txt = "Welcome to python programming \"Vikings\" in Information Technology and Engineering"
txt2 = "This is a string name : \"String\""

print(txt)
print(txt2)

txt3 = "It's my pet"
print(txt3)

''' \\ backslash'''
txt4 = "This will insert one \\" 
print(txt4)

''' \t '''
txt5 = "Hello \t Guys"
print(txt5)

''' \r : Carriage Return'''
txt6 = "FuckYo\ru"
print(txt6)

txt7 = "H\fello"
print(txt7)

''' \ooo : Octal value'''
#A backslash followed by three integers will result in a octal value:
txt = "\101\145\154\154\157"
print(txt) 

#A backslash followed by an 'x' and a hex number represents a hex value:
txt = "\x61\x65\x6c\x6c\x6f"
print(txt) 

# Methods String

# capitalize()  : converts the first character to upper case
name = "vann"
print(name.capitalize())

# casefold() : converts string into lower case
name = "SonA"
print(name.casefold())

# center() : Returns a centered string
string = "Hello"
print(string.center(60))

# count() : Returns the number of times a specified value occurs in a string
name = "Vann Sona"
print(name.count('n'))

# encode() : Returns an encoded version of the string
name = "SonaVann"
print(name.encode())

txt = "My name is Ståle"

x = txt.encode()

print(x)

# endswith() : returns True if the string ends with the specified value, otherwise False.
name = "VannSona"
print(name.endswith("s"))

# expandtabs() : sets the tab size to the specified number of whitespaces.
name = "H\te\tl\tl\to"
print(name.expandtabs(100))

# find() : method finds the first occurrence of the specified value.
name = "Vann Sona"
print(name.find("S"))

# format() : method formats the specified value(s) and insert them inside the string's placeholder.
string = f"Hello {name}"
print(string.format(name = "Vann Sona"))

txt = "My name is {0}, I'm {age}".format("Vann Sona", age = 19)
print(txt)

# format_map() : 
