# 1. Check First Character
#     * Take a string from the user.
#     * Check whether it starts with a vowel.
#     * Use startswith().
from tkinter import constants

text = input("Enter a string: ")
if text.lower().startswith(("a", "e", "i", "o", "u")):
    print("Starts with a vowel")
else:
    print("Does not start with a vowel")

# 2. Username Validation
#     * Accept a username.
#     * Check whether it:
#         * Has at least 5 characters.
#         * Contains no spaces.
#         * Starts with a letter.
#     * Print "Valid" or "Invalid".
username = input("Enter username: ")

if len(username) < 5:
    print("Invalid")
elif " " in username:
    print("Invalid")
elif not username[0].isalpha():
    print("Invalid")
else:
    print("Valid")

# 3. Email Validation
#     * Accept an email address.
#     * Check whether it contains "@" and "."
#     * Also verify that "@" occurs before "."

email = input("Enter email: ")

if "@" in email and "." in email and email.index("@") < email.index("."):
    print("Valid email")
else:
    print("Invalid email")


# 4. Password Strength
    # * Accept a password.
    # * Check:
    #     * Length is at least 8.
    #     * Contains uppercase letters.
    #     * Contains lowercase letters.
    #     * Contains a digit.
    # * Print "Strong", "Medium"
password=input("enter password: ")
if len(password) < 6:
    print("Weak")
elif len(password) < 8:
    print("Medium")
elif password.islower():
    print("Medium")
elif password.isupper():
    print("Medium")
else:
    print("Strong")

# 5. String Ending Check
#     * Accept a filename.
#     * Check whether it ends with .jpg, .png, or .pdf.
#     * Print the corresponding file type.

filename=input("enter a filename: ")
if filename.endswith(".jpg"):
    print("JPG file")
elif filename.endswith(".png"):
    print("PNG file")
elif filename.endswith(".pdf"):
    print("PDF file")
else:
    print("Invalid file type")

# 6. Palindrome Checker
#     * Accept a string.
#     * Remove spaces and convert it to lowercase.
#     * Check whether it is a palindrome.

text=input("Enter a string: ")
text=text.replace(" ","")
text=text.lower()
if text==text[::-1]:
    print("palindrome")
else:
    print("Not a palindrome")

# 7. count Character Type
#     * Accept a string.
#     * Count vowels, consonants, digits, and spaces.
#     * Print which category has the highest count

text=input("Enter a string: ")
vowels=0
constants=0
digits=0
spaces=0

for char in text:
    if char.lower() in "aeiou":
        vowels=vowels+1
    elif char.isalpha():
        constants=constants+1
    elif char.isdigit():
        digits=digits+1
    elif char.isspace():
        spaces=spaces+1

highest=max(vowels,constants,digits,spaces)

if vowels==highest:
    print("vowels has highest count")
elif constants==highest:
    print("constants has highest count")
elif digits==highest:
    print("digits has highest count")
else:
    print("spaces has highest count")


# 8. Word Length Classification
#     * Accept a word.
#     * Use len() to classify it:
#         * 1–3 → "Short"
#         * 4–6 → "Medium"
#         * 7+ → "Long"
word=input("Enter a word: ")
if len(word) <=3:
    print("Short")
elif len(word) <=6:
    print("Medium")
else:
    print("Long")


# 9. Replace Sensitive Word
#     * Accept a sentence.
#     * If the sentence contains "bad", replace it with "*".
#     * Otherwise print "No inappropriate words found"
sentence=input("Enter a sentence: ")
if "bad" in sentence:
    sentence = sentence.replace("bad", "*")
    print(sentence)
else:
    print("No inappropriate words found")


# 10. Name Validation
#     * Accept a person’s name.
#     * Remove leading/trailing spaces.
#     * Check whether the name contains only alphabets and spaces.
#     * Print the properly formatted name using title().
name=input("Enter a name: ")
name=name.strip()
if name.replace(" ","").isalnum():
    print("Properly formatted name:",name.title())
else:
    print("Invalid name")

# 11.String Search
#     * Accept a sentence and a search word.
#     * Check whether the search word exists.
#     * Print:
#         * "Found at beginning"
#         * "Found at end"
#         * "Found in middle"
#         * "Not found"

sentence=input("Enter a sentence: ")
word=input("Enter search word:")
if sentence.startswith(word):
    print("Found at beginning")
elif sentence.endswith(word):
    print("Found at end")
elif word in sentence:
    print("Found at middle")
else:
    print("Not found")

# 12. Extract Domain
#     * Accept an email address.
#     * Extract the domain using string methods.
#     * Handle at least Gmail, Yahoo, and Outlook.
email = input("Enter email: ").lower()
domain = email.split("@")[1]
if "gmail" in domain:
    print("Gmail")
elif "yahoo" in domain:
    print("Yahoo")
elif "outlook" in domain:
    print("Outlook")
else:
    print("Other domain")

# 13. Duplicate Word Detection
#     * Accept a sentence.
#     * Check whether the sentence contains the same word more than once.
#     * Ignore case differences.
sentence = input("Enter a sentence: ")

sentence = sentence.lower()

words = sentence.split()

seen = []

for word in words:
    if word in seen:
        print("Duplicate word:", word)
    else:
        seen.append(word)


# 14. Vowel Replacement
#     * Accept a string.
#     * If the string contains vowels, replace all vowels with *.
#     * Otherwise print "No vowels found".
text = input("Enter a string: ")
if "a" in text:
    text = text.replace("a", "*")
if "e" in text:
    text = text.replace("e", "*")
if "i" in text:
    text = text.replace("i", "*")
if "o" in text:
    text = text.replace("o", "*")
if "u" in text:
    text = text.replace("u", "*")
print(text)

# 15. Shopping Item Validation
#     * Accept an item name.
#     * Remove unnecessary spaces and convert it to lowercase.
#     * Check whether it is one of:
#         apple, banana, orange, mango.
#     * Print whether the item is available.
item = input("Enter item: ").strip().lower()
if item == "apple" or item == "banana" or item == "orange" or item == "mango":
    print("Item is available")
else:
    print("Item is not available")