# 1.wap to count the number of characters in the string without using len function
text=input("Enter a string: ")
count=0
for char in text:
    count=count+1
print("Number of characters: ",count)

# 2.wap to count number of vowels and consonants using the string
text=input("Enter a string: ")
vowels=0
consonants=0
for char in text:
    if char in "aeiouAEIOU":
        vowels=vowels+1
    elif char.isalpha():
        consonants=consonants+1
print("Number of vowels: ",vowels)
print("Number of consonants: ",consonants)

# 3. wap to count how many times particular characters occurs in the string
text=input("Enter a string: ")
char=input("Enter a character to count: ")
count=0
for ch in text:
    if ch == char:
        count=count+1
print("characters occurs",count,"times")

# 4. wap print all characters are even index position in given string
text=input("Enter a string: ")
for i in range(len(text)):
    if i%2==0:
        print(text[i])

# 5. wap to print reverse string using for loop
text=input("Enter a string: ")
for i in range(len(text)-1,-1,-1):
    print(text[i],end="")

# 6. wap to count number of uppercase and lowercase characters in a string
text=input("Enter a string: ")
uppercase=0
lowercase=0
for char in text:
    if char.isupper():
        uppercase=uppercase+1
    elif char.islower():
        lowercase=lowercase+1
print("Number of uppercase: ",uppercase)
print("Number of lowercase: ",lowercase)

# 7. wap to count numbers of digits present in a string
text=input("Enter a string: ")
digits=0
for char in text:
    if char.isdigit():
        digits=digits+1
print("Number of digits: ",digits)

# 8. wap to check whatever given string in palindrome using loop ->(palimdrome is forward and backward
text=input("Enter a string: ")
reverse=text[::-1]
if (text == reverse):
    print("Palindrome")
else:
    print("Not a palindrome")