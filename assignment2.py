# 1. Find length
text = "Hello Python"
print(len(text))

# 2. Convert to uppercase
text = "Hello Python"
print(text.upper())

# 3. Convert to lowercase
text = "Hello Python"
print(text.lower())

# 4. Capitalize first character
text = "hello python"
print(text.capitalize())

# 5. Capitalize every word
text = "hello python programming"
print(text.title())

# 6. Remove leading and trailing spaces
text = "   Hello Python   "
print(text.strip())

# 7. Remove leading spaces
text = "   Hello Python"
print(text.lstrip())

# 8. Remove trailing spaces
text = "Hello Python   "
print(text.rstrip())

# 9. Count a character
text = "banana"
print(text.count("a"))

# 10. Find position of a word
text = "I love Python"
print(text.find("Python"))

# 11. Replace Python with Java
text = "I love Python"
print(text.replace("Python", "Java"))

# 12. Check if string starts with Hello
text = "Hello Python"
print(text.startswith("Hello"))

# 13. Check if string ends with .com
text = "google.com"
print(text.endswith(".com"))

# 14. Check if string contains only alphabets
text = "Python"
print(text.isalpha())

# 15. Check if string contains only digits
text = "12345"
print(text.isdigit())

# 16. Check if string is alphanumeric
text = "Python123"
print(text.isalnum())

# 17. Check if string is lowercase
text = "hello"
print(text.islower())

# 18. Check if string is uppercase
text = "HELLO"
print(text.isupper())

# 19. Split sentence into words
text = "Python is easy"
print(text.split())

# 20. Join words into a sentence
words = ["Python", "is", "easy"]
print(" ".join(words))