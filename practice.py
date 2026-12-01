# list [] -> is data structure which can store homogeneous and heterogeneous

names=['kunal','shri','banana']
print(names)

x=[]
print(type(x))

# list using indexing
mix=['kunla','chinmay','harisha',1,23,4,True,[2,3,5,7]]
print(mix)

# list using constructor
fruits=list(['kunal','shri','banana'])
print(fruits)

# list mutation methods
# add operator -> append,insert,extend
# append means add the element to the end of the list
fruits=['banana','water meleon','kiwi','orange']
print(fruits)
fruits.append('mango')
print(fruits)

# insert method
fruits.insert(1,'straberry')
print(fruits)
fruits.insert(2,'apple')
print(fruits)

# extend method
fruits.extend(['apple','banana'])
print(fruits)

# delete operator
fruits.remove('apple')
print(fruits)

# del keyword
del fruits[2]
print(fruits)

print(fruits[0:3])

fruits[1]='apple'
print(fruits)

# count method
print(fruits.count('apple'))

# sort method
numbers=[1,2,3,4,5,6,7,8,9,10]
numbers.sort(reverse=True) # -> this modifies original list
print(numbers)

fruits.sort()
print(fruits)

# copy method
companies=['dell',[2,3,4],'wizzybox','cognizant']
new_companies=companies.copy() # shallow copy
print(new_companies)
print(companies)

new_companies[1][1]=6
print(new_companies)
print(companies)

for fruit in fruits:
    print(fruit)


