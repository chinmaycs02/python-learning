# Looping -> is iterating through the same set of code

# Looping structures in python

# while , for

# while loop

# syntax

# while < condition >:
#      // code

number=0
while number<25:
    print(number)# code which needs to be iterated
    number=number+1

# For loop

# syntax

# for var_name is iterated

# iterated which is an object which follows  __iter__

name='kavya'

#print(name.__dir__())

for char in name:
    print(char)

# range function

for i in range(1,10):
    print(i)

for i in range(4,10):
    print(i)

language="python"
for i in range(len(language)):
    print(language[i])

# Enumerate function

# syntax

for index ,i in enumerate(language,start=1):
    print(index)

# break and continue

# break-> it will break at a certain condition
# continue-> it will skip on certain condition but will not exist

# break

for i in range(10):
    if i==6:
     break
    print(i)

# continue

for i in range(10):

    if i==6:
        continue
    print(i)

for i in range(-9,-1,1):
    print(i)