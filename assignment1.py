string = "Hi Welcome to python"

# 1. Print every alternate character
print(string[::4])

# 2. Print every alternate character in reverse order
print(string[::-4])

# 3. Print the string in reversed order
print(string[::-1])

# 4. Print extension of filename
filename = "Youtube.txt"
print(filename.split(".")[-1])

# 5. Print only filename
print(filename.split(".")[0])

# 6. Print only protocol
url = "https://google.com"
print(url.split(":")[0])

# 7. Print only domain
print(url.split("//")[1])
