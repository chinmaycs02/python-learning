# Function

# Functions are reusable piece of code which can be called again and again
# You need to call or invoke the function
# Re usability
# efficient code

# Functions -> builtin functions
# user defined functions32q

# using keyword def we will create the function

# syntax

# def function_name(param1,param2.....param n):
#    Re usable code
#    return value

#  def login redbus(username,password):
#     enter(username)
#     enter(password)
#     clik on login

# print(5+5)
# print(3+4)
# print(3+1)

def add_two_numbers(num1, num2):
    print(num1 + num2)


# call the function
#  invoke the function

add_two_numbers(1,2)
add_two_numbers(3,4)
add_two_numbers(5,6)

def greet(name):  # function with arguments
    print(f"Hi {name} Welcome to Hubli ")

greet('Thanusha')
greet('Hemantha')
greet('Chinu')

def get_gender(gender):
    if gender == 'm':
        print('Gender is male')
    elif gender== 'f':
        print('Gender is female')
    else:
        print('Gender is unknown')

get_gender('m')
get_gender('f')
get_gender('n')

def add_3_numbers(num1, num2, num3): # function having return value
    result=num1 + num2 + num3
    return result

print(add_3_numbers(1,2,3))

def get_gender_details(gender):
    if gender == 'm':
        return 'Gender is male'
    elif gender == 'f':
        return 'Gender is female'
    else:
        return 'Gender is unknown'
print(get_gender_details('m'))
print(get_gender_details('f'))
print(get_gender_details('n'))

# Function with default arguments

def employee_details(name,company='wizzybox'): # Function with default arguments
    return f'The employee {name} is working in {company}'
print(employee_details('Hemantha'))
print(employee_details('Chinu','infosys'))
print(employee_details('Thanusha','wipro'))

name='chinnu'

def convert_uppercase(name):
    return name.upper()
print(convert_uppercase('Hemantha'))

def concat_strings(str1,str2):
    concat_string=str1+" "+str2
    return concat_string
print(concat_strings('Hemantha','M'))

numbers=[13,5,8,9,1,3,5,67]

def sort_list(list_name):
    new_list=sorted(list_name)
    return new_list

print(sort_list(numbers))





# variable  length arguments

# The length of the arguments varies as per the scenario

def add(num1,num2):
    return num1+num2

print(add(1,2))

# syntax

# def func(*args):
   #//Code

def add(*numbers):
    sum=0
    print(type(numbers)) # the data type of variable length arguments
    for number in numbers:
        sum=sum+number
    return sum

print(add(1,2,3,4))
print(add(6,7))
print(add(1,2,3,4,5,6,7,8,9))

students=['thanusha','hemantha','chinmay','kavya','shrishail']

def greet(*names):
    print(names)
    for name in names:
        print(f"hi {name} welcome to python session")

greet('thanusha')
greet('pradhumna','chinmay','abc')
greet(*students)

# default arguments and variable length of arguments

def student(name,college,*marks):
    print(f"The name of the student is {name}")
    print(f"The college of the student is {college}")
    total=0
    for mark in marks:
        total=total+mark
    percentage=(total/600)*100
    return percentage

print(student('chinmay','kle',76,78,99,88,77,88))

# variable length keyword arguments
# **kwargs -> variables keyword arguments

# syntax
# decoraters , friiii files and lyamda functions
def func_name(**kwargs): # -> keyword arguments
    print(type(kwargs))
    for key in kwargs.keys():
        print(key)
    for value in kwargs.values():
        print(value)
    for key,value in kwargs.items():
        print(key,value)

func_name(name='predumaan sir',age=40,location='bangalore')

def calculate_percentage_student(name,college,**marks): # -> (name,college)-> mandatory arguments and (**marks)-> merging
    print(f"The name of the student is {name}")
    print(f"The college of the student is {college}")
    total=0
    for value in marks.values():
        total=total+value
    percentage=(total/600)*100
    return percentage

print(calculate_percentage_student('chinmay','KLE',physics=80,chemistry=90,maths=85,english=98,kannada=100,hindi=80))


# decorators

# Modifying the functionality dynamically without affecting the original function

def greet():
    print("Good Morning")

# greet() # invoking the function
# print(greet) # it will shows the memeory allocation of it

# first class functions -> function is passed as an argument into another function
def welcome(func):
    print(func)

welcome(greet())

# Nested function

def outer_function():
    print("this is outer function")
    def inner_function():
        print("this is inner function")
    inner_function()

outer_function()

# Closures
# def return_string():
#     return'good morning'

# LEGB -> local->enclosed->global->builtin

def outer_func(func):
    #x=10 # enclosed scope
    def inner_func():
        #x=5 # local scope
        new_string=func()
        return new_string.upper()
    return inner_func  # closures


# decorator
@outer_func
def return_string():
    return "Good Morning"

print(return_string())

output=outer_func(return_string)
print(output)

print(outer_func(return_string()))

def convert_upper(func):
    def inner_func(str1,str2):
        output=func(str1,str2)
        new_name=output.split(" ")
        new_str=new_name[0].upper()+" "+new_name[1]
        return new_str
    return inner_func

@convert_upper
def concat_string(str1,str2):
    return str1+" "+str2

print(concat_string('Chinmay','S'))

def sort_function(func):
    def inner_func(*args):
        output=func(*args)
        new_str=sorted(output[0])
        return new_str
    return inner_func
num=[7,5,4,3,4,5,2,1,4]

@sort_function
def sort_number(*numbers):
    return numbers

print(sort_number(num))

def uppercase_decorator(func):
    def inner_func(*args):
        output=func(*args)
        new_string=output.upper()
        return new_string
    return inner_func
@uppercase_decorator
def student_name(name):
    return name

print(student_name('chinmay'))

def lowercase_decorator(func):
    def inner_func(*args):
        output=func(*args)
        new_string=output.lower()
        return new_string
    return inner_func
@lowercase_decorator
def student_name(name):
    return name
print(student_name('CHINMAY'))

# Lambda function

# Lambda function are in ananymous functions which can be written dynamically
# Lambda function are created using lambda

# In This normal function is
def add(a,b):
    return a+b
print(add(3,4))

# IN Lambda function are
add = lambda a,b: a+b
print(add(3,4))

# Lambda syntax
#lambda arguments: expression

# lambda -> keyword is used to create a lambda function
# arguments -> input passed to the function
# : -> separates input and expression
# expression -> operation performed by the function

# square of numnber

square = lambda x:x*x
print(square(4))

# find largest number

largest = lambda a,b:a if a>b else b
print(largest(3,4))

# check even or odd

check = lambda x:"even"if x%2==0 else "odd"
print(check(2))

# CUBE of number

cube =lambda x:x*x*x
print(cube(4))









