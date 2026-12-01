# 1. Write a function greet() that prints "Hello, World!".from assignment3 import name


def greet():
    print('Hello World')
greet()

# 2. Write a function that accepts a name and prints a greeting.

def greet(name):
    print(f'Hello{name} to python world')
greet('chichuchanga')

# 3. Write a function that accepts two numbers and returns their sum.

def add_two_numbers(num1, num2):
    result=num1 + num2
    return result
print(add_two_numbers(3,4))

# 4. Write a function to check whether a number is even or odd.

def check_even_odd(numbers):
    if numbers % 2 == 0:
        return 'even'
    else:
        return 'odd'
print(check_even_odd(5))

# 5. Write a function to find the square of a number.

def square_number(number):
    result=number * number
    return result
print(square_number(5))


# 6. Write a function to find the largest of two numbers.

def largest_number(num1,num2):
    if num1>num2:
        return num1
    else:
        return num2
print(largest_number(40,57))

# 7. Write a function to find the largest of three numbers.

def largest_of_three(num1,num2,num3):
    if num1>num2 and num1>num3:
        return num1
    elif num2>num1 and num2>num3:
        return num2
    else:
        return num3
print(largest_of_three(40,57,66))

# 8. Write a function to calculate the area of a circle.

def area_of_circle(radius):
 result=radius*radius
 return result
print(area_of_circle(5))

# 9. Write a function to convert Celsius to Fahrenheit.


# 10. Write a function to calculate the factorial of a number.

def factorial(number):
    result=1
    for i in range(1,number+1):
        result=result*i
    return result
print(factorial(5))

# 11. Write a function to reverse a string.

def reverse_string(name):
    result=name[::-1]
    return result
print (reverse_string('chinnu'))

# 12. Write a function to check whether a string is a palindrome.

def check_palindrome(name):
    if name==name[::-1]:
        return 'Palindrome'
    else:
        return 'Not Palindrome'

print(check_palindrome('chinnu'))
print(check_palindrome('madam'))

# 13. Write a function to count vowels in a string.

def count_vowels(name):
    count=0
    for char in name:
        if char.lower() in ['a','e','i','o','u']:
            count=count+1
    return count
print(count_vowels('chinnu'))

# 14. Write a function to find the number of words in a sentence.

def count_words(sentence):
    words=sentence.split()
    return len(words)
print(count_words('chinnu is learning in python'))

# 19. Write a function to remove duplicate elements from a list.

numbers=[2,3,4,5,6,7,3,2,3,3]

def remove_duplicate(numbers):
    new_list=[]
    for number in numbers:
        if number not in new_list:
         new_list.append(number)
    return new_list
print(remove_duplicate(numbers))

# 20. Write a function that accepts a list and returns a list containing only even numbers.

numbers=[2,3,4,5,6,7,3,2,3,3]
def get_even_numbers(numbers):
    even=[]
    for number in numbers:
        if number%2==0:
            even.append(number)
    return even
print(get_even_numbers(numbers))

# 21. Write a function to find the second-largest number in a list.

numbers=[10,20,30,40,50]
def second_largest(numbers):
    new_list=sorted(set(numbers))
    if len(new_list)<2:
        return 'second largest element does not exist'
    return new_list[-2]
print(second_largest(numbers))

# 24. Write a function find_sum(numbers) that accepts a list of numbers and returns their sum.

def find_sum(numbers):
    total=0
    for number in numbers:
        total=total+number
    return total

print(find_sum([10,20,30,40,50]))

# 25. Write a function find_even_numbers(numbers) that returns all even numbers from a list.

def find_even_numbers(numbers):
    even_numbers=[]
    for number in numbers:
        if number%2==0:
            even_numbers.append(number)
    return(even_numbers)

print(find_even_numbers([10,20,30,43,55]))

# 26. Write a function find_odd_numbers(numbers) that returns all odd numbers from a list.

def find_odd_numbers(numbers):
    odd_numbers=[]
    for number in numbers:
        if number%2!=0:
            odd_numbers.append(number)
    return(odd_numbers)

print(find_odd_numbers([10,20,30,43,55]))

# 27. Write a function find_largest(numbers) that returns the largest number without using max().

def find_largest(numbers):
    largest=0
    for number in numbers:
        if number>largest:
            largest=number
    return largest

print(find_largest([10,20,30,43,55]))

# 28. Write a function remove_duplicates(numbers) that accepts a list and returns a list without duplicate values.

def remove_duplicate(numbers):
    new_list=[]
    for number in numbers:
        if number not in new_list:
            new_list.append(number)
    return new_list

print(remove_duplicate([10,20,30,43,55,10,20]))

# 36. Create a function employee_details(name, age, department) and call it using keyword arguments.
def employee_details(name,age,department):
    print(f"The employee name is {name}")
    print(f"The employee age is {age}")
    print(f"The employee department is {department}")

print(employee_details('chinnu',50,'IT'))

# 37. Create a function book_details(title, author, price) and call it by passing the arguments in a different order using keyword arguments.

def book_details(title,author,price):
    print(f"The book title is {title}")
    print(f"The book author is {author}")
    print(f"The book price is {price}")

print(book_details(price=5000000,author='chinmay sindagimath',title='python programming'))

# 38. Create a function student_marks(name, math, science, english) and call it using only keyword arguments.

def student_marks(name,math,science,english):
    print(f"The student name is {name}")
    print(f"The student marks is {math}")
    print(f"The student science is {science}")
    print(f"The student english is {english}")
    total=math+science+english
    percentage=(total/300)*100
    return percentage

print(student_marks('chiinu',55,56,77))

# 39. Create a function calculate_rectangle(length, width) and call it once using positional arguments and once using keyword arguments.

def calculate_rectangle(length,width):
    area=length*width
    return area

print(calculate_rectangle(10,5))

# 40. Create a function product_details(name, price, quantity=1) and demonstrate different combinations of positional and keyword arguments.

def product_details(name,price,quantity=1):
    print(f"The product name is {name}")
    print(f"The product price is {price}")
    print(f"The product quantity is {quantity}")
    total=price*quantity

print(product_details('kurkure',55,2))
print(product_details('foutuner',5500000))

