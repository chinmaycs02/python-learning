# Data structure
import numbers

from pip._internal import locations

# list,tuple,set,dictionary -> container data types

# List
# Data structure [list1,list2.....list n]
# List is a data structure which can store both homogeneous and heterogeneous

# list is mutable data structure

# List can be created in 3 ways
# []
# using list conductor
# List comprehension

# using[]
x=[] # -> empty list
print(type(x))

names=['chinmay','harisha','kunal']
print(names)

# List supports indexing
mix=['apple','mango','banana',1,2,3,4,True,False,55,50,[1,2,3]]
print(mix)

# list by using constructor
fruits=list(['apple','grapes','kiwi','water melon'])
print(fruits)


# list mutation methods
# Add operation -> append,insert,extend

# append -> adds the element to the end of list
fruits=['apple','grapes','kiwi','water melon']
fruits.append('banana')
print(fruits)

# insert
fruits.insert(2,'orange')
fruits.insert(3,'mango')
print(fruits)

# extend
fruits.extend(['litchie','pineapple','guava'])
print(fruits)

# delete operations

# remove method

fruits.remove('pineapple')
print(fruits)

# del keyword

del fruits[1]
print(fruits)

#print(fruits[0:3])

fruits[1]='grapes'

print(fruits)

# count

print(fruits.count('banana'))

# del fruits
#fruits.clear()
#print(fruits)

# sorting -> sort()

numbers=[3,4,55,67,98,34]
numbers.sort(reverse=True) # -> this modifies the original list

print(numbers)

fruits.sort()
print(fruits)

# copy
companies=['dell',[1,2,3],'micro','google','wizzybox']

new_companies=companies.copy() # shallow copy

print(companies)
print(new_companies)

new_companies[1][1]=5

print(new_companies)
print(companies)

print(id(new_companies[1][1]))
print(id(companies[1][1]))

# looping on the list

for fruit in fruits:
    print(fruit)

# Tuple
# Characteristics

# Tuple is denoted/created with paranthesis - > (ele1,ele2,ele3....ele n)
# Tuple is immutable
# Tuple is also indexing
# Tuple is faster than list - > execution

names=('fruits','vegetables','groceries','medicines','toys',1,2,3,[1,2,3])
print(type(names))

print(names)
print(names[-1])

print(names[1])

x=(1,2,3,4)
y=[1,2,3,4]

# __sizeof__ -> how much space it is occupying in the memory

print(x.__sizeof__())
print(y.__sizeof__())

# creation of tuple with single element

numbers=('11',)

print(type(numbers))

# packing and unpacking of tuple

# packing -> creation of a tuple

# unpacking

fruits=('apple','mango','banana','kiwi','grapes')
print(fruits[2:5])

red,yellow,raw,brown,green=fruits

print(red)
print(yellow)
print(raw)
print(brown)
print(green)

red,*others=fruits

print(red)
print(others)

*others,green=fruits
print(green)
print(others)

# methods

name=('chinnu','hemantha','thanusha','sumantha')
names_lst=list(name)
print(names_lst)
new_names=[]
for name in names_lst:
    new_names.append(name.upper())

print(tuple(new_names))

# index

# -> return the index of specified item

print(names_lst.index('chinnu'))

# count

# -> gives the count

print(names_lst.count('chinnu'))

# iterate on a loop
for name in names_lst:
    print(name)

numbers=tuple((1,2))
print(numbers)

# dictionary

# Dictionary stores the data in a key and a value pair
# Dictionary is mutable
# Dictionary key should be immutable

# Boundary between {}
# using the dictionary constructor
# dictionary comprehension


a={} # Empty dictionary
print(type(a))

person_details={'firstname':'Pradyumna',
                'lastname':'Ramachandra',
                'age':40,
                'location':'bangalore'}

print(person_details)

# using the dictionary constructor

skillset=dict({'programming':'python',
               'language':['english,kannada'],
               'sports':('cricket','badminton','volleyball')})

print(skillset)

# getting the value from dictionary

# get method

print(person_details.get('firstname'))
print(skillset.get('language'))

# accessing by index

print(person_details['age'])
print(skillset['sports'])

# change the values in the dictionary
# add , modify, delete


car={'brand':'ford',
     'model':'ecosport',
     'year':2022
     }

# added a new key and a value pair
car['color']='white'

print(car)

car['year']=2023

print(car)

# update method

car.update({'owner name':'yashashwini'})


print(car)

owner_details={'owner':'yashashwini','location':'bangalore','age':22}

car.update(owner_details)

print(car)


# to remove elements from a dictionary

# pop ()

print(car)

car.pop('owner name')

print(car)

# pop item

#print(car.popitem())
#print(car.popitem())

# Iterating on a dictionary -> going through its item one by one

print(car.__dir__())

# Iterating dictionary through keys

for key in car.keys():
    print(key)

# Iterating dictionary through values

for value in car.values():
    print(value)

# Iterating through keys and values

for key,value in car.items():
    print(key,value)


# membership operator in dictionary

print('owner' in car)
print('color' not in car)

print('bangalore' in car['location'])

print(car)

# clear method

car.clear()
print(car)

# del method
car={'model':'manual','brand':'benz','year':2026}
del car['model']
print(car)

# sorting in dictionary
print(sorted(car))


a=[3,45,6,67,9]
print(sorted(a))

# merging two dictionary

d1={'fname':'steve','lname':'jobs'}
d2={'company':'apple','age':56}

d3={**d1,**d2}

print(d3)

# Nested dictionary

details={'1':{'name':'chinnu','location':'hubli','age':24},
          '2':{'name':'hemantha','location':'gudlapete','age':22},
          '3':{'name':'tanusha','location':'bellary','age':21,'skillset':['java','python']}}
print(details.get('1'))
print(details.get('2'))
print(details.get('3'))

print(details['1']['name'])
print(details['2']['location'])
print(details['3'].get('skillset'))

# update method

details['2']['location']='bangalore'
print(details['2'])

# details.update({'2':{'location':'bangalore'}})    -> this will not work currently
# print(details)

#iterating on nested dictionary

for key,value in details.items():
    print(key+":")
    for inner_key,inner_value in value.items():
        print(inner_key,":",inner_value)

#list comprehensions-> is an elegant way and efficient way

# syntax for list comprehension
a=[]
# output_variable=[output expression for var in iterable condition]
words='human'

word_list=[]

for char in words:
     word_list.append(char)
print(word_list)

word_list=[ char for char in words ]
print(word_list)

numbers=[1,2,3,4,5,6,7,8,9,10]

odd=[]
even=[]

for number in numbers:
   if number % 2 == 0:
        even.append(number)
   else:
        odd.append(number)

print(odd)
print(even)

even=[number for number in numbers if number % 2 == 0]
odd=[number for number in numbers if number % 2 != 0]

print(odd)
print(even)

number_by_five=[]

for number in range(1,51):
   if number % 5 == 0:
      number_by_five.append(number)

print(number_by_five)

number_by_five=[number for number in range(1,51) if number % 5 == 0]
print(number_by_five)

# Generator

#test_data=[i for i in range(100000000)] -> list is not taking that[] much, tuple is taking ()
test_data=(i for i in range(1000))

for data in test_data:
    print(data)

print(type(test_data))

# set comprehension

name='chinnu'

name_set=set()

for char in name:
    name_set.add(char)
print(name_set)

name_set={char for char in name }
print(name_set)

name='rockybhai'
name_upper={char.upper() for char in name }
print(name_upper)

# dictionary comprehension

# output_variable={key:value for var in iterable condition

names_list={'chinna','praduyman','hemantha','thanushaaa','kavya'}
names_dict={}
for name in names_list:
    names_dict[name]=len(name)
print(names_dict)

name_dict={name:len(name) for name in names_list}
print(name_dict)

name_dict={len(name):name for name in names_list}
print(name_dict)

