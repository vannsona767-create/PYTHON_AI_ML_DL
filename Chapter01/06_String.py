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


