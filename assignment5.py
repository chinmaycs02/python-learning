# 1. Create a list of 10 integers and print all the elements.
numbers=[1,2,3,4,5,6,7,8,9,10]
print(numbers)

# 2. Find the length of a list without using len().
name=['tupel']
count=0
for i in name:
    count+=1
print(count)

# 3. Find the largest and smallest element in a list without using max() or min().
numbers=[23,5,40,14,35]
largest=numbers[0]
smallest=numbers[0]
for i in numbers:
    if i>largest:
        largest=i
    if i<smallest:
        smallest=i
print("largest:",largest)
print("smallest:",smallest)

# 4. Calculate the sum of all elements in a list without using sum().
number=[44,56,78]
calculate=0
for i in number:
    calculate+=i
print(calculate)

# 5. Count how many even and odd numbers are present in a list.
numbers=[23,46,53,42,8]
even=0
odd=0
for i in numbers:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("even numbers:",even)
print("odd numbers:",odd)

# 6. Find the second-largest element in a list.
number=[10,20,300,40]
number.sort()
print(number[-2])

# 7. Reverse a list without using reverse() or slicing.
name=['kiran','manoj','kattu','puttu']
for i in range(len(name)-1,-1,-1):
    print(name[i])

# 8. Remove all duplicate elements from a list.
name=['kiran','manoj','kattu','kiran','puttu','ragavendra']
new_name=[]
for i in name:
    if i not in new_name:
        new_name.append(i)
print(new_name)

# 9. Find the frequency of each element in a list.
numbers = [10, 4, 10, 5, 4, 10]

for i in numbers:
    if numbers.index(i) == numbers.index(i):
        count = 0

        for j in numbers:
            if i == j:
                count += 1

        print(i, ":", count)
# 10. Find the elements that occur only once in a list.
numbers = [10, 4, 10, 5, 4, 10,76,85]
for i in numbers:
    count=0
    for j in numbers:
        if i == j:
            count += 1
    if count==1:
        print(i)

# 11. Given a list of numbers, create a new list containing only numbers greater than 50.
numbers=[35,78,93,67,34,23]
new_list=[]
for number in numbers:
    if number > 50:
        new_list.append(number)
print(new_list)

# 12. Create a list containing the squares of all numbers in another list.
numbers=[44,56,78]
new_list=[]
for number in numbers:
    square=number*number
    new_list.append(square)
print(new_list)

# 13. Find all prime numbers from a list.
numbers = [45, 67, 82, 34, 56]
prime = []
for number in numbers:
    count = 0
    for i in range(1, number + 1):
        if number % i == 0:
            count += 1
    if count == 2:
        prime.append(number)
print(prime)

# 14. Find the common elements between two lists.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
common = []
for number in list1:
    if number in list2:
        common.append(number)
print(common)

# 15. Find elements that are present in the first list but not in the second list.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
new_list = []
for number in list1:
    if number not in list2:
        new_list.append(number)
print(new_list)

# 16. Separate positive, negative, and zero values into three different lists.
numbers = [10, -5, 0, 25, -8, 0, 15, -2]
positive = []
negative = []
zero = []
for number in numbers:
    if number > 0:
        positive.append(number)
    elif number < 0:
        negative.append(number)
    else:
        zero.append(number)
print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)

# 17. Move all zeros in a list to the end while maintaining the order of other elements.
numbers = [0, 5, 0, 10, 20, 0, 30]
new_list = []
for number in numbers:
    if number != 0:
        new_list.append(number)
for number in numbers:
    if number == 0:
        new_list.append(number)
print(new_list)

# 18. Find the sum of elements at even indexes and odd indexes separately.
numbers = [10, 20, 30, 40, 50]
even_sum = 0
odd_sum = 0
for i in range(len(numbers)):
    if i % 2 == 0:
        even_sum += numbers[i]
    else:
        odd_sum += numbers[i]
print("Even index sum:", even_sum)
print("Odd index sum:", odd_sum)

# 19. Find the longest string in a list of strings.
names = ["Ram", "Chinmay", "Kiran", "Manoj"]
longest = ""
for name in names:
    if len(name) > len(longest):
        longest = name
print(longest)

# 20. Count how many strings in a list start and end with the same character.
names = ["madam", "apple", "level", "hello", "radar"]
count = 0
for name in names:
    if name[0] == name[-1]:
        count += 1
print(count)

# 31. Create a tuple containing different data types and print each element.
my_tuple = (10, "Chinmay", 20.5, True)

for item in my_tuple:
    print(item)

# 32. Find the length of a tuple without using len().
my_tuple = (10, 20, 30, 40, 50)
count = 0
for item in my_tuple:
    count += 1
print(count)

# 33. Find the largest and smallest number in a tuple without using max() or min().
numbers = (45, 12, 78, 34, 90, 23)
largest = numbers[0]
smallest = numbers[0]
for number in numbers:
    if number > largest:
        largest = number
    if number < smallest:
        smallest = number
print("Largest:", largest)
print("Smallest:", smallest)

# 34. Count the occurrences of a particular element in a tuple without using count().
numbers = (10, 20, 10, 30, 10, 40)
search = 10
count = 0
for number in numbers:
    if number == search:
        count += 1
print(count)

# 35. Find the index of a particular element without using index().
numbers = (10, 20, 30, 40, 50)
search = 30
for i in range(len(numbers)):
    if numbers[i] == search:
        print("Index:", i)

# 36. Reverse a tuple without using slicing.
numbers = (10, 20, 30, 40, 50)
reverse = ()
for i in range(len(numbers) - 1, -1, -1):
    reverse += (numbers[i],)
print(reverse)

# 37. Convert a tuple into a list, modify it, and convert it back into a tuple.
numbers = (10, 20, 30)
my_list = list(numbers)
my_list.append(40)
numbers = tuple(my_list)
print(numbers)

# 38. Check whether a given element exists in a tuple.
numbers = (10, 20, 30, 40)
search = 30
if search in numbers:
    print("Element exists")
else:
    print("Element does not exist")

# 39. Find the sum of all numeric elements in a tuple.
numbers = (10, 20, 30, 40)
total = 0
for number in numbers:
    total += number
print(total)

# 40. Remove duplicate elements from a tuple and create a new tuple.
numbers = (10, 20, 10, 30, 20, 40, 30)
new_tuple = ()
for number in numbers:
    if number not in new_tuple:
        new_tuple += (number,)
print(new_tuple)