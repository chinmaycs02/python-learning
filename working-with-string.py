# Strings -> string is collection of character/text

# len()

# strings are immutable -> once you create you cannot change
# boundary is " "

name="chinmay"

print(len(name))

sentence=""" # Doc string or multiline string
  welcome python
"""
print(len(sentence))


name=str("chinmay")# using string conductor
something ="" # empty
print(len(something))

# raw string : is  used in backslashes \ in literal character
greet="Hi welcome to Session\training"

print(greet)

# using raw string "r"

greet=r"hi welcome to session\training"

print(greet)

# regular string
greet="Hello\task from python\n world"
print(greet)

# memory allocation in string

a='hello' # support indexing
# 01234
print(id(a))
#print(a[0])

print(id(a[0]))

print(id(a[2]))
print(id(a[3]))

# String methods

# capitalize

a='hello world'
print(a.capitalize())

# upper case() , lowercase()

greet="Good Morning"
print(greet.upper())
print(greet.lower())

# len()
print(len(greet))

# strip()

greet="  Good Morning  "
print(greet.strip()) # remove white space

# swapcase()
print(greet.swapcase())

# count()

greet="  Good Morning  "

print(greet.count('o'))

print(greet.count('Good'))

# find() -> does not give an exception but returns -1 if not present
name="kavya"
print(name.find("z"))
# rfind
print(name.rfind("a"))

# index()
name="thanusha"

print(name.index("n"))
print(name.index("a"))
print(name.rindex("u"))

# replace()
sentence="python is fun"

new_sentence=sentence.replace("python","java")
print(new_sentence)

# startswith endswith
name="my name is chinnu"

print(name.startswith("my"))
print(name.endswith("chinmay"))

# split()
print(name.split("is"))

#print(name.isalpha()) -> returns is true if all characters in the string alphabet
#print(name.isalnum()) -> returns is true if all characters in the string alphabet
#print(name.isdigit()) -> returns is true if all string characters are digit
#print(name.islower()) -> returns is true if all the alphabets string are lowercase
#print(name.isupper()) -> returns is true if all the alphabets string are uppercase
#print(name.isspace()) -> returns is true if all characters in string are space


