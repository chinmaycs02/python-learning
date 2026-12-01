# 1. Create a dictionary containing the details of a student: name, age, course, and marks. Print each value.
from assignment5 import total

students={'name':'chinnu','age':24,'course':'python full stack','marks':70}

print(students['name'])
print(students['age'])
print(students['course'])
print(students['marks'])

# 2. Create a dictionary of 5 fruits and their prices. Print all the fruit names.

fruits={'apple':30,'orange':40,'banana':70,'mango':50,'graphes':60}
for fruit in fruits.keys():
    print(fruit)

# 3. Create a dictionary of 5 employees and their salaries. Print the employees whose salary is greater than $50,000.

employees={'chinnu':70000,'hemantha':60000,'thanusha':55000,'shri':40000,'muttu':45000}
for name,salary in employees.items():
    if salary>50000:
     print(name,salary)


# 4. Write a program to add a new key-value pair to an existing dictionary.

car={'brand':'toyota','model':'fortuner','year':2027}

car['color']='black'
print(car)

# 5. Write a program to update the value of an existing key.

car={'brand':'toyota','model':'fortuner','year':2027}

car['color']='white'
print(car)

# 6. Write a program to remove a key from a dictionary.

car={'brand':'toyota','model':'fortuner','year':2027,'color':'red'}
print(car)

del car['color']
print(car)

# 7. Write a program to check whether a given key exists in a dictionary.

car={'brand':'toyota','model':'fortuner','year':2027,'color':'red'}
if 'brand' in car:
    print('key exists')
else:
    print('key does not exist')

# 8. Write a program to find the number of key-value pairs in a dictionary.

car={'brand':'toyota','model':'fortuner','year':2027,'color':'red'}
print(len(car))

# 9. Write a program to print all keys and values separately.

car={'brand':'toyota','model':'fortuner','year':2027,'color':'red'}

for key in car.keys():
    print(key)

for value in car.values():
    print(value)

# 10. Write a program to find the sum of all values in a dictionary.

marks={'maths':30,'english':40,'python':60,'java':45}
total=0
for value in marks.values():
    total=total+value
print(total)