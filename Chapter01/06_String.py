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
txt = "Hehhe hi, {0}"
print(txt.format("sona"))

# format_map() : method formats the specified values of a dictionary and insert them inside the string's placeholders.

myValue = {"name" : "Sona", "age" : 19}
myText = "Hello, my name is {name}. I am {age} years old"
print(myText.format_map(myValue))

myValue = {'brand' : 'Ford', "year" : 2000}
myText = "I have a car brand {brand} that made in {year}".format_map(myValue)
print(myText)

# index() : finds the first occurrence of the specified value.
'''string.index(value, start, end)'''
txt = "Hello, welcome to python"
print(txt.index("e", 1, 5))

x = txt.index("e")
print(x)

txt = "yHAHAH"
c = txt.index("y") # 
b = txt.find("o") # return -1 when there is no "o" in string
print(c)
print(b)


# isalnum() : returns True if all the characters are alphanumeric, meaning alphabet letter (a-z) and numbers (0-9). Example of characters that are not alphabet letters: (space)!#%&? etc.

txt = "][]"
print(txt.isalnum())
txt = "123"
print(txt.isalnum())


# isalpha() :  returns True if all the characters are alphabet letters (a-z). Example of characters that are not alphabet letters: (space)!#%&? etc.

txt = "123"
print(txt.isalpha())

txt = "HelloGuy" 
print(txt.isalnum())

# isascii() : returns True if all the characters are ascii characters  (a-z).

char = "00"
print(char.isascii())

# isdecimal() : returns True if all the characters are decimals (0-9). This method can also be used on unicode objects. See example below.

string = "\u0030" # unicode for 0
print(string.isdecimal())
string = "\u0047"
print(string.isdecimal())

# isdigit() : returns True if all the characters are digits, otherwise False.

a = "\u0047"
print(a.isdigit())
b = "\u00B2"
print(b.isdigit())

# isidentifier() : returns True if the string is a valid identifier, otherwise False. A string is considered a valid identifier if it only contains alphanumeric letters (a-z) and (0-9), or underscores (_). A valid identifier cannot start with a number, or contain any spaces. Everythind is like naming the variable

a = "Hello"
print(a.isidentifier())
b = "2hello"
print(b.isidentifier())
c = "hello guy"
print(c.isidentifier())
d = "Hello_guy"
print(d.isidentifier())
e = "_h1"
print(e.isidentifier())

# islower() : returns True if all the characters are in lower case, otherwise False. Numbers, symbols and spaces are not checked, only alphabet characters.

string1 = "hello what's up guys!"
string2 = "Hello what's up guys!" 
print(string1.islower()) # True
print(string2.islower()) # False

# isnumeric() : returns True if all the characters are numeric (0-9), otherwise False. Exponents, like ² and ¾ are also considered to be numeric values. "-1" and "1.5" are NOT considered numeric values, because all the characters in the string must be numeric, and the - and the . are not.

print("Numeric")
num = "123"
print(num.isnumeric())
num = "ass"
print(num.isnumeric())
num = "12c"
print(num.isnumeric())
num = "-2"
print(num.isnumeric())
num = "1.5"
print(num.isnumeric()) # not numeric

# isprintable() : Returns True if all characters in the string are printable

string = "Hello"
print(string.isprintable())

string = '3'
print(string.isprintable())

# isspace() :

string = " "
print(string.isspace())     # true

string = "fhf"
print(string.isspace())     # false

# istitle() : Returns True if the string follows the rules of a title

string = "Hello"
print(string.istitle())

s = "sona"
print(s.istitle())

s = "22 sona"
print(s.istitle())

# isupper() : Returns True if all characters in the string are upper case

s = "HELLO"
print(s.isupper())

s = "helHGD"
print(s.isupper())

s = "hhhhhhhhhhhhh"
print(s.isupper())

# join() : Joins the elements of an iterable to the end of the string

myTuple = ("Vann", "Sokha", "Loune","Samnang")
# name = "Sona"
print("#".join(myTuple))

# ljust() : Returns a left justified version of the string

string = "Hello"
txt = "This my first day at university"
print(string.ljust(20) + txt)

# lower() : Converts a string into lower case

string = "HELLO"
print(string.lower())

# lstip() : Returns a left trim version of the string

txt = "     banana      "
print("all of fruit", txt.lstrip(), "is my favorite")

# maketrans() : Returns a translation table to be used in translations

string = "Hello"
mytable = str.maketrans("H", "S")
print(string.translate(mytable))

# partition() : Returns a tuple where the string is parted into three parts

string = "Banana is my favorite fruit"
print(string.partition("my"))

# repace() : Returns a string where a specified value is replaced with a specified value

string = "Hello guy, this is my first day at university"
print(string.replace("guy", "sona"))

# rfind() : Searches the string for a specified value and returns the last position of where it was found
        # turn -1 if the string is not found
string = "My name is Sona, this name \"Sona\" is named by my mom"

print(string.rfind("Sona", 0, 100))





